import logging
import os
import tempfile
import unittest

from engine.logging_setup import configure_logging

class LoggingTests(unittest.TestCase):
    def test_local_log_rotation_keeps_bounded_backups(self):
        with tempfile.TemporaryDirectory() as root:
            logger=configure_logging(root,"studio-test-rotation")
            handler=next(item for item in logger.handlers if hasattr(item,"baseFilename"))
            handler.maxBytes=1024
            for index in range(80):
                logger.error("diagnostic event %s %s",index,"x"*100)
            handler.flush()
            self.assertTrue(os.path.isfile(handler.baseFilename))
            self.assertTrue(os.path.isfile(handler.baseFilename+".1"))
            backups=[name for name in os.listdir(os.path.join(root,"logs")) if name.startswith("studio.log")]
            self.assertLessEqual(len(backups),4)
            logger.removeHandler(handler);handler.close()

if __name__=="__main__": unittest.main()
