from pdf417 import encode, render_image

# FULL AAMVA FORMAT DRIVER LICENSE DATA (REALISTIC STRUCTURE)
data = """
@
ANSI 636026100001DL00310265DLDAQM460901046901
DCSMILLER
DDE N
DACROMAIN
DDFN
DADD
DDGN
DCU
DCA5
DCBNONE
DCDNONE
DBD20250831
DBB19690401
DBA20290401
DBC1
DAU158 cm
DAYBLK
DAG12700 RUE DE MONTIGNY
DAIMONTREAL
DAJQC
DAKH1A0A1
DCGCAN
DCFPECL08TA6
DCK2572139
DDAN
DDB20250831

# Generate barcode
codes = encode(data.strip(), columns=6, security_level=5)

# Render to image
img = render_image(codes, scale=3, ratio=3, padding=10)

# Save the image
img.save("driver_license_barcode.png")

print("✅ Barcode saved as 'driver_license_barcode.png'")
