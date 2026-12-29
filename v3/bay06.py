# Dynamo CPython3, one selected Revit window. Read-only.
import clr, json
clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import (BuiltInParameter as BP, BuiltInCategory,
    UnitUtils, UnitTypeId, Material, StorageType, LocationPoint, ElementId)
e = UnwrapElement(IN[0])
def mm(x):
    return round(UnitUtils.ConvertFromInternalUnits(x, UnitTypeId.Millimeters), 3)
def length(key):
    for obj in (e, e.Symbol):
        p = obj.get_Parameter(key)
        if p and p.HasValue and p.StorageType == StorageType.Double:
            return mm(p.AsDouble())
    raise ValueError("Missing length " + str(key))
def read():
    if not e or e.Category.Id != ElementId(BuiltInCategory.OST_Windows):
        raise ValueError("Select a single window")
    if not isinstance(e.Location, LocationPoint):
        raise ValueError("Point location required")
    point = e.Location.Point
    level = e.Document.GetElement(e.LevelId)
    if not level or not str(IN[1] or "").strip():
        raise ValueError("Level and revision required")
    params = [p for obj in (e,e.Symbol) for p in obj.GetParameters(str(IN[2]))
              if p.HasValue and p.StorageType == StorageType.ElementId]
    if len(params) != 1:
        raise ValueError("Supply a unique assigned material parameter")
    material = e.Document.GetElement(params[0].AsElementId())
    if not isinstance(material,Material):
        raise ValueError("Material must be explicitly assigned")
    return dict(source="Revit", uid=e.UniqueId, typeId=e.Symbol.UniqueId,
                level=level.Name, revision=str(IN[1]).strip(), units="mm",
                frame="Revit internal", x=mm(point.X), y=mm(point.Y), z=mm(point.Z),
                width=length(BP.WINDOW_WIDTH), height=length(BP.WINDOW_HEIGHT),
                sill=length(BP.INSTANCE_SILL_HEIGHT_PARAM), finish=material.Name)
try:
    OUT = json.dumps(read())
except Exception as err:
    OUT = json.dumps({"error": str(err)})
