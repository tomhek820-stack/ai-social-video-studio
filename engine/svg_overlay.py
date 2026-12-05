"""Safe, dependency-free SVG subset rasterizer for per-scene vector overlays.

Only primitive shapes are supported. Scripts, external references, CSS, filters,
paths, images, entities and network-loaded resources are deliberately rejected.
"""
import math
import re
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw

_ALLOWED={"svg","g","rect","circle","ellipse","line","polygon","polyline"}
_ROOT_ATTRS={"xmlns","width","height","viewBox"}
_GROUP_ATTRS={"opacity"}
_SHAPE_ATTRS={"x","y","width","height","rx","cx","cy","r","ry","x1","y1","x2","y2","points",
              "fill","stroke","stroke-width","opacity","fill-opacity","stroke-opacity"}
_PALETTE={"white":"#ffffff","black":"#000000","cyan":"#00e5ff","yellow":"#ffdc5a","red":"#ff5555","blue":"#4287ff"}

def _number(value,label,minimum=-100000,maximum=100000):
    try: result=float(value)
    except (TypeError,ValueError): raise ValueError("قيمة SVG غير رقمية: "+label)
    if not math.isfinite(result) or not minimum<=result<=maximum:
        raise ValueError("قيمة SVG خارج النطاق: "+label)
    return result

def _color(value,opacity=1.0):
    if value in (None,"","none"): return None
    value=_PALETTE.get(str(value).lower(),str(value))
    if not re.fullmatch(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?",value):
        raise ValueError("لون SVG غير مدعوم؛ استخدم #RGB أو #RRGGBB")
    raw=value[1:]
    if len(raw)==3: raw="".join(ch*2 for ch in raw)
    rgb=tuple(int(raw[i:i+2],16) for i in (0,2,4))
    alpha=round(max(0,min(1,opacity))*255)
    return (*rgb,alpha)

def parse_svg_overlay(source):
    source=str(source or "")
    if not source.strip(): return None
    if len(source)>12000: raise ValueError("طبقة SVG تتجاوز 12000 حرف")
    lowered=source.lower()
    if any(token in lowered for token in ("<!doctype","<!entity","<script","<foreignobject","href=","url(","javascript:","<image","<filter","<path")):
        raise ValueError("طبقة SVG تحتوي على تعليمات أو موارد غير مسموحة")
    try: root=ET.fromstring(source)
    except ET.ParseError as exc: raise ValueError("صيغة SVG غير صالحة: "+str(exc))
    if root.tag.split("}")[-1]!="svg": raise ValueError("يجب أن يكون العنصر الجذر svg")
    attrs=root.attrib
    if set(attrs)-_ROOT_ATTRS: raise ValueError("خصائص جذر SVG غير مدعومة")
    view=attrs.get("viewBox","0 0 1080 1920").replace(","," ").split()
    if len(view)!=4: raise ValueError("viewBox يجب أن يحتوي أربعة أرقام")
    x,y,w,h=(_number(v,"viewBox") for v in view)
    if w<=0 or h<=0: raise ValueError("أبعاد viewBox يجب أن تكون موجبة")
    count=0
    def inspect(node,depth=0):
        nonlocal count
        tag=node.tag.split("}")[-1]
        if tag not in _ALLOWED: raise ValueError("عنصر SVG غير مدعوم: "+tag)
        if depth>4: raise ValueError("تداخل مجموعات SVG عميق جداً")
        allowed=_ROOT_ATTRS if tag=="svg" else _GROUP_ATTRS if tag=="g" else _SHAPE_ATTRS
        if set(node.attrib)-allowed: raise ValueError("خصائص SVG غير مدعومة في "+tag)
        if "opacity" in node.attrib: _number(node.attrib["opacity"],"opacity",0,1)
        if node.text and node.text.strip(): raise ValueError("النص داخل SVG غير مدعوم؛ استخدم حقول العنوان والترجمة")
        if tag not in {"svg","g"}:
            count+=1
            numeric={"x","y","width","height","rx","cx","cy","r","ry","x1","y1","x2","y2","stroke-width"}
            for key in numeric:
                if key in node.attrib:
                    _number(node.attrib[key],key,0,100000) if key in {"width","height","rx","r","ry","stroke-width"} else _number(node.attrib[key],key)
            for key in {"opacity","fill-opacity","stroke-opacity"}:
                if key in node.attrib: _number(node.attrib[key],key,0,1)
            for key in {"fill","stroke"}:
                if key in node.attrib: _color(node.attrib[key])
            if tag=="rect" and (_number(node.attrib.get("width",0),"width",0,100000)<=0 or _number(node.attrib.get("height",0),"height",0,100000)<=0):
                raise ValueError("عرض وارتفاع SVG rect يجب أن يكونا موجبين")
            if tag=="circle" and _number(node.attrib.get("r",0),"radius",0,100000)<=0:
                raise ValueError("نصف قطر SVG circle يجب أن يكون موجباً")
            if tag=="ellipse" and (_number(node.attrib.get("rx",0),"rx",0,100000)<=0 or _number(node.attrib.get("ry",0),"ry",0,100000)<=0):
                raise ValueError("أنصاف أقطار SVG ellipse يجب أن تكون موجبة")
            if tag in {"polygon","polyline"}:
                values=re.findall(r"[-+]?(?:\d*\.)?\d+",node.attrib.get("points",""))
                if len(values)<4 or len(values)>200 or len(values)%2:
                    raise ValueError("نقاط SVG غير صالحة")
                for value in values: _number(value,"point")
        if count>100: raise ValueError("طبقة SVG تتجاوز 100 شكل")
        for child in list(node):
            inspect(child,depth+1)
        if tag not in {"svg","g"} and list(node): raise ValueError("العناصر الهندسية لا تقبل عناصر متداخلة")
    inspect(root)
    return root,(x,y,w,h)

def render_svg_overlay(source,width,height):
    parsed=parse_svg_overlay(source)
    layer=Image.new("RGBA",(width,height),(0,0,0,0))
    if not parsed: return layer
    root,(vx,vy,vw,vh)=parsed
    sx=width/vw;sy=height/vh
    draw=ImageDraw.Draw(layer)
    def coord(value,origin,scale,label):
        return ( _number(value,label)-origin )*scale
    def walk(node,parent_opacity=1.0):
        tag=node.tag.split("}")[-1];a=node.attrib
        opacity=parent_opacity*_number(a.get("opacity",1),"opacity",0,1)
        if tag=="g":
            for child in list(node):walk(child,opacity)
            return
        fill=_color(a.get("fill","#ffffff"),opacity*_number(a.get("fill-opacity",1),"fill-opacity",0,1))
        stroke=_color(a.get("stroke"),opacity*_number(a.get("stroke-opacity",1),"stroke-opacity",0,1))
        sw=max(1,round(_number(a.get("stroke-width",1),"stroke-width",0,30)*min(sx,sy)))
        if tag=="rect":
            x=coord(a.get("x",0),vx,sx,"x");y=coord(a.get("y",0),vy,sy,"y")
            w=_number(a.get("width",0),"width",0,100000)*sx;h=_number(a.get("height",0),"height",0,100000)*sy
            box=(round(x),round(y),round(x+w),round(y+h))
            rx=_number(a.get("rx",0),"rx",0,100000)*min(sx,sy)
            if rx: draw.rounded_rectangle(box,radius=round(rx),fill=fill,outline=stroke,width=sw)
            else: draw.rectangle(box,fill=fill,outline=stroke,width=sw)
        elif tag in {"circle","ellipse"}:
            cx=coord(a.get("cx",0),vx,sx,"cx");cy=coord(a.get("cy",0),vy,sy,"cy")
            rx=_number(a.get("r" if tag=="circle" else "rx",0),"radius",0,100000)*sx
            ry=_number(a.get("r" if tag=="circle" else "ry",0),"radius",0,100000)*sy
            draw.ellipse((round(cx-rx),round(cy-ry),round(cx+rx),round(cy+ry)),fill=fill,outline=stroke,width=sw)
        elif tag=="line":
            points=(coord(a.get("x1",0),vx,sx,"x1"),coord(a.get("y1",0),vy,sy,"y1"),
                    coord(a.get("x2",0),vx,sx,"x2"),coord(a.get("y2",0),vy,sy,"y2"))
            if stroke: draw.line(points,fill=stroke,width=sw)
        elif tag in {"polygon","polyline"}:
            values=re.findall(r"[-+]?(?:\d*\.)?\d+",a.get("points",""))
            if len(values)<4 or len(values)>200 or len(values)%2: raise ValueError("نقاط SVG غير صالحة")
            points=[(round(coord(values[i],vx,sx,"point")),round(coord(values[i+1],vy,sy,"point"))) for i in range(0,len(values),2)]
            if tag=="polygon": draw.polygon(points,fill=fill,outline=stroke)
            elif stroke: draw.line(points,fill=stroke,width=sw)
    for child in list(root):walk(child)
    return layer
