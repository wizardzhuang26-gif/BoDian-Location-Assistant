"""泊点坐标转换模块节选。函数参数顺序为纬度、经度。"""
import math

def forward(lat, lon):
    x,y=lon-105.0,lat-35.0
    dlat=-100+2*x+3*y+0.2*y*y+0.1*x*y+0.2*math.sqrt(abs(x))
    dlat+=(20*math.sin(6*x*math.pi)+20*math.sin(2*x*math.pi))*2/3
    dlat+=(20*math.sin(y*math.pi)+40*math.sin(y*math.pi/3))*2/3
    dlat+=(160*math.sin(y*math.pi/12)+320*math.sin(y*math.pi/30))*2/3
    dlon=300+x+2*y+0.1*x*x+0.1*x*y+0.1*math.sqrt(abs(x))
    dlon+=(20*math.sin(6*x*math.pi)+20*math.sin(2*x*math.pi))*2/3
    dlon+=(20*math.sin(x*math.pi)+40*math.sin(x*math.pi/3))*2/3
    dlon+=(150*math.sin(x*math.pi/12)+300*math.sin(x*math.pi/30))*2/3
    rad=lat/180*math.pi; magic=1-0.00669342162296594323*math.sin(rad)**2
    dlat=dlat*180/((6378245*(1-0.00669342162296594323))/(magic*math.sqrt(magic))*math.pi)
    dlon=dlon*180/(6378245/math.sqrt(magic)*math.cos(rad)*math.pi)
    return lat+dlat,lon+dlon

def validate_coordinates(lat, lon):
    lat, lon = float(lat), float(lon)
    if not (math.isfinite(lat) and math.isfinite(lon) and -90 <= lat <= 90 and -180 <= lon <= 180):
        raise ValueError('纬度应在 -90 到 90 之间，经度应在 -180 到 180 之间。')
    return lat, lon


def to_wgs84(lat, lon, system):
    lat, lon = validate_coordinates(lat, lon)
    if system == 'WGS84': return lat, lon
    if system != 'GCJ-02': raise ValueError('不支持此坐标格式。')
    if not (0.8293 <= lat <= 55.8271 and 72.004 <= lon <= 137.8347):
        raise ValueError('GCJ-02 换算仅用于中国大陆附近坐标；其他地区请选择 WGS84。')
    target = lat, lon
    for _ in range(8):
        a, b = forward(lat, lon)
        lat -= a - target[0]; lon -= b - target[1]
    return validate_coordinates(lat, lon)


