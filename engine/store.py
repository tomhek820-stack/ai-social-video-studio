"""SQLite persistence for projects and render jobs (no external services)."""
import json
import os
import sqlite3
import threading
import time
import uuid

_DB_LOCK = threading.RLock()

class Store:
    def __init__(self, path=None):
        self.path = path or os.environ.get("STUDIO_DB", os.path.join(os.path.dirname(os.path.dirname(__file__)), "studio.sqlite3"))
        os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
        self._init()

    def _connect(self):
        db = sqlite3.connect(self.path, timeout=15)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        return db

    def _init(self):
        with _DB_LOCK, self._connect() as db:
            db.execute("PRAGMA journal_mode=WAL")
            db.executescript("""
            CREATE TABLE IF NOT EXISTS projects(
              id TEXT PRIMARY KEY, title TEXT NOT NULL, data TEXT NOT NULL,
              created_at REAL NOT NULL, updated_at REAL NOT NULL);
            CREATE TABLE IF NOT EXISTS jobs(
              id TEXT PRIMARY KEY, project_id TEXT, status TEXT NOT NULL,
              progress INTEGER NOT NULL DEFAULT 0, message TEXT NOT NULL DEFAULT '',
              error TEXT, output_dir TEXT, created_at REAL NOT NULL, updated_at REAL NOT NULL,
              FOREIGN KEY(project_id) REFERENCES projects(id) ON DELETE SET NULL);
            CREATE INDEX IF NOT EXISTS jobs_status_idx ON jobs(status);
            """)

    def save_project(self, data, project_id=None):
        if not isinstance(data, dict):
            raise ValueError("بيانات المشروع غير صالحة")
        now=time.time(); pid=project_id or uuid.uuid4().hex
        title=str(data.get("title") or data.get("topic") or "مشروع جديد")[:160]
        payload=json.dumps(data, ensure_ascii=False)
        with _DB_LOCK, self._connect() as db:
            db.execute("""INSERT INTO projects(id,title,data,created_at,updated_at)
              VALUES(?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET
              title=excluded.title,data=excluded.data,updated_at=excluded.updated_at""",
              (pid,title,payload,now,now))
        return pid

    def get_project(self, project_id):
        with self._connect() as db:
            row=db.execute("SELECT * FROM projects WHERE id=?",(project_id,)).fetchone()
        return self._project(row) if row else None

    def list_projects(self, limit=100):
        limit=max(1,min(int(limit),200))
        with self._connect() as db:
            rows=db.execute("SELECT * FROM projects ORDER BY updated_at DESC LIMIT ?",(limit,)).fetchall()
        return [self._project(r) for r in rows]

    @staticmethod
    def _project(row):
        return {"id":row["id"],"title":row["title"],"data":json.loads(row["data"]),
                "created_at":row["created_at"],"updated_at":row["updated_at"]}

    def delete_project(self, project_id):
        with _DB_LOCK, self._connect() as db:
            cur=db.execute("DELETE FROM projects WHERE id=?",(project_id,))
        return cur.rowcount > 0

    def create_job(self, job_id=None, project_id=None, output_dir=None):
        jid=job_id or uuid.uuid4().hex; now=time.time()
        with _DB_LOCK, self._connect() as db:
            db.execute("INSERT INTO jobs(id,project_id,status,progress,message,output_dir,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?)",
                       (jid,project_id,"queued",0,"في قائمة الانتظار",output_dir,now,now))
        return jid

    def update_job(self, job_id, status=None, progress=None, message=None, error=None, output_dir=None):
        allowed={"queued","running","done","error","cancelled"}
        if status is not None and status not in allowed: raise ValueError("حالة مهمة غير صالحة")
        fields=[]; values=[]
        for key,value in (("status",status),("progress",progress),("message",message),("error",error),("output_dir",output_dir)):
            if value is not None:
                if key=="progress": value=max(0,min(100,int(value)))
                fields.append(key+"=?"); values.append(value)
        if not fields: return
        fields.append("updated_at=?"); values.append(time.time()); values.append(job_id)
        with _DB_LOCK, self._connect() as db:
            db.execute("UPDATE jobs SET "+",".join(fields)+" WHERE id=?",values)

    def get_job(self, job_id):
        with self._connect() as db:
            row=db.execute("SELECT * FROM jobs WHERE id=?",(job_id,)).fetchone()
        return dict(row) if row else None

    def list_jobs(self, limit=100):
        """Return newest persistent jobs with their project title for the download center."""
        limit=max(1,min(int(limit),200))
        with self._connect() as db:
            rows=db.execute("""SELECT jobs.*,projects.title AS project_title
                FROM jobs LEFT JOIN projects ON projects.id=jobs.project_id
                ORDER BY jobs.created_at DESC LIMIT ?""",(limit,)).fetchall()
        return [dict(row) for row in rows]

    def recover_interrupted_jobs(self):
        """Mark orphaned in-flight jobs after a process restart; never fake completion."""
        with _DB_LOCK, self._connect() as db:
            cur=db.execute("UPDATE jobs SET status='error',message=?,error=?,updated_at=? WHERE status IN ('queued','running')",
                           ("توقفت العملية قبل اكتمال المهمة","تم استرداد المهمة بعد إعادة تشغيل الخادم",time.time()))
        return cur.rowcount
