import pymap3d as pm

# ORIGIN
lat0 = 21.028000
lon0 = 105.804000
alt0 = 0    # dùng MSL luôn

# POINT
lat = 21.028300
lon = 105.804200
alt = 0     # MSL

e, n, u = pm.geodetic2enu(
    lat, lon, alt,
    lat0, lon0, alt0
)

print(f"E={e:.2f}, N={n:.2f}, U={u:.2f}")
