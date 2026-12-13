# AHT Agrology – Cartographic Output
**Automatic generation of the map layout and the area summary by land class (ArcMap / Python)**

**Generación automática de la salida cartográfica y del resumen de áreas por clase de tierra (ArcMap / Python)**

---

## English

### Overview
Each municipality's *Homogeneous Land Areas* (AHT) must be delivered as a finished map plus a table with the area of every land class. Doing this by hand for each municipality means repeating the same steps: zooming to the municipality, applying the symbology, rewriting the layout title and adding up areas.

This ArcMap script tool automates all of it. From the municipality feature class and a template map document (MXD), it generates a ready-to-review map and an Excel summary.

### How it works
1. The tool looks in the template MXD for the **symbology layer** (name containing `LAYER`, e.g. `LAYER_BASE`) and the **AHT layer** (name containing `AHT` or `AREA`).
2. The data frame extent is set to the AHT layer and the symbology of `LAYER_BASE` is applied to it.
3. The layout title is rewritten with the municipality, department and current year (upper case, with accents).
4. The area of every land class is added up from the feature class (`has`, `AREA` or `Area` field), and a table is built with each class's area and potential value.
5. The table is saved as an Excel file and a copy of the map is saved as a new MXD.

### Parameters
| # | Parameter | Description |
|---|-----------|-------------|
| 0 | Feature class | Municipality's AHT feature class |
| 1 | Template MXD | Map document with the layers described below |
| 2 | Municipality name | Used in the title and in the file names |
| 3 | Department name | Used in the title |
| 4 | Output folder | Where the files are saved |

### Template MXD requirements
- A layer named `LAYER_BASE` holding the symbology by land class.
- The municipality's AHT layer, whose name contains `AHT` or `Area`.
- Any additional layers (boundaries, rasters, etc.) can be added freely.
- The layout must contain at least one text element; the first one is used as the title.

### Output
- `AHT_<MUNICIPALITY>.mxd`: map with updated extent, symbology and title.
- `df_LEYENDA_<MUNICIPALITY>.xls`: area (ha) and potential value per land class.

### Repository structure
```
├── AHT_Salida_Carto.py   # ArcMap script tool
├── requirements.txt
├── .gitignore
└── README.md
```

### Requirements and usage
- ArcGIS Desktop (ArcMap) 10.x, which provides `arcpy.mapping` and Python 2.7. This tool is **not** written for ArcGIS Pro.
- `pandas` and `xlwt` available in that Python environment (see `requirements.txt`).
- Add `AHT_Salida_Carto.py` as a script tool in a toolbox with the five parameters above and run it from ArcMap.

### Data availability
The feature classes and the template MXD are **not included**: they are restricted-use and/or depend on institutional data. The expected inputs are described above.

### Notes
- Developed for the Agrology Subdirectorate workflow.
- Author: **Juan José Toro Yepes** · juantoro31296@gmail.com

---

## Español

### Descripción general
Las *Áreas Homogéneas de Tierras* (AHT) de cada municipio deben entregarse como un mapa terminado y una tabla con el área de cada clase de tierra. Hacerlo a mano para cada municipio implica repetir siempre los mismos pasos: ajustar la vista al municipio, aplicar la simbología, reescribir el título del layout y sumar las áreas.

Esta herramienta de script de ArcMap automatiza todo el proceso. A partir del feature class del municipio y de un documento de mapa plantilla (MXD), genera un mapa listo para revisión y un resumen en Excel.

### Cómo funciona
1. La herramienta busca en el MXD plantilla la **capa de simbología** (nombre con `LAYER`, por ejemplo `LAYER_BASE`) y la **capa de AHT** (nombre con `AHT` o `AREA`).
2. Se ajusta el extent del data frame a la capa de AHT y se le aplica la simbología de `LAYER_BASE`.
3. Se reescribe el título del layout con el municipio, el departamento y el año actual (en mayúsculas y con tildes).
4. Se suma el área de cada clase de tierra desde el feature class (campo `has`, `AREA` o `Area`) y se arma una tabla con el área y el valor potencial de cada clase.
5. La tabla se guarda en Excel y se guarda una copia del mapa como nuevo MXD.

### Parámetros
| # | Parámetro | Descripción |
|---|-----------|-------------|
| 0 | Feature class | Feature class de AHT del municipio |
| 1 | MXD plantilla | Documento de mapa con las capas descritas abajo |
| 2 | Nombre del municipio | Se usa en el título y en los nombres de archivo |
| 3 | Nombre del departamento | Se usa en el título |
| 4 | Carpeta de salida | Donde se guardan los archivos |

### Requisitos de la plantilla MXD
- Una capa llamada `LAYER_BASE` con la simbología por clase de tierra.
- La capa de AHT del municipio, cuyo nombre contenga `AHT` o `Area`.
- Se pueden agregar libremente otras capas (límites, ráster, etc.).
- El layout debe tener al menos un elemento de texto; el primero se usa como título.

### Resultados
- `AHT_<MUNICIPIO>.mxd`: mapa con extent, simbología y título actualizados.
- `df_LEYENDA_<MUNICIPIO>.xls`: área (ha) y valor potencial por clase de tierra.

### Estructura del repositorio
```
├── AHT_Salida_Carto.py   # herramienta de script de ArcMap
├── requirements.txt
├── .gitignore
└── README.md
```

### Requisitos y uso
- ArcGIS Desktop (ArcMap) 10.x, que incluye `arcpy.mapping` y Python 2.7. Esta herramienta **no** está escrita para ArcGIS Pro.
- `pandas` y `xlwt` disponibles en ese entorno de Python (ver `requirements.txt`).
- Agregar `AHT_Salida_Carto.py` como herramienta de script en una toolbox con los cinco parámetros anteriores y ejecutarla desde ArcMap.

### Disponibilidad de datos
Los feature classes y el MXD plantilla **no se incluyen**: son de uso restringido y/o dependen de datos institucionales. Las entradas esperadas están descritas arriba.

### Notas
- Desarrollada para el flujo de trabajo de la Subdirección de Agrología.
- Autor: **Juan José Toro Yepes** · juantoro31296@gmail.com
