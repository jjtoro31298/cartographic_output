#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# ---------------------------------------------------------------------------
# EN: ArcMap (ArcGIS Desktop 10.x, Python 2.7) script tool that produces the
#     cartographic output of a municipality's Homogeneous Land Areas (AHT).
#     Starting from the municipality feature class and a template MXD, it:
#       1. finds the symbology layer (name containing "LAYER", i.e. LAYER_BASE)
#          and the AHT layer (name containing "AHT" or "AREA");
#       2. zooms the data frame to the AHT layer and applies the symbology;
#       3. updates the layout title with municipality, department and year;
#       4. adds up the area (ha) of each land class and saves it, with its
#          potential value, as df_LEYENDA_<MUNICIPALITY>.xls;
#       5. saves a copy of the map as AHT_<MUNICIPALITY>.mxd.
#     Parameters: (0) municipality feature class, (1) template MXD,
#     (2) municipality name, (3) department name, (4) output folder.
#
# ES: Herramienta de script de ArcMap (ArcGIS Desktop 10.x, Python 2.7) que
#     genera la salida cartográfica de las Áreas Homogéneas de Tierras (AHT) de
#     un municipio. A partir del feature class del municipio y de un MXD
#     plantilla, la herramienta:
#       1. ubica la capa de simbología (nombre con "LAYER", es decir LAYER_BASE)
#          y la capa de AHT (nombre con "AHT" o "AREA");
#       2. ajusta el extent del data frame a la capa de AHT y aplica la
#          simbología;
#       3. actualiza el título del layout con municipio, departamento y año;
#       4. suma el área (ha) de cada clase de tierra y la guarda, con su valor
#          potencial, en df_LEYENDA_<MUNICIPIO>.xls;
#       5. guarda una copia del mapa como AHT_<MUNICIPIO>.mxd.
#     Parámetros: (0) feature class del municipio, (1) MXD plantilla,
#     (2) nombre del municipio, (3) nombre del departamento, (4) carpeta de salida.
# ---------------------------------------------------------------------------


import warnings
warnings.filterwarnings('ignore')

# Import arcpy module
import arcpy
import pandas as pd
from datetime import date
import unicodedata  


#Parametros necesarios

#FeatureClass del municipio
shp_suelos = arcpy.GetParameterAsText(0)


#Dic con VP y Clase
clases = [ 1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12,13]
vp = [92, 80, 73, 67, 61, 55, 49, 44, 38, 30, 23, 17, 6]

dic_vp_clases = {clase:valor_pot for clase, valor_pot in zip(clases, vp)}

#Abrir MXD
#Ruta donde está el MXD a editar
path_mxd = arcpy.GetParameterAsText(1)
mxd = arcpy.mapping.MapDocument(path_mxd)
df = arcpy.mapping.ListDataFrames(mxd)[0]
layers_mxd = arcpy.mapping.ListLayers(mxd)

#Se toma la layer de la simbología
for k, capa_simb in enumerate(layers_mxd):
    simb_layer = capa_simb.name
    simb_layer_name = simb_layer.upper()
    if 'LAYER' in simb_layer_name:
        layer_base = layers_mxd[k]

#Se toma la layer de la AHT
for i, capa in enumerate(layers_mxd):
    nombre_lyr = capa.name
    name_mayus = nombre_lyr.upper()
    if 'AHT' in name_mayus or 'aht' in name_mayus or 'AREA' in name_mayus:
        layer_aht = layers_mxd[i]

#Actualizar extent
df.extent = layer_aht.getExtent()

#Actauliza simbología
arcpy.ApplySymbologyFromLayer_management(layer_aht, layer_base) 

#Actualiza título
text_mpio = arcpy.GetParameterAsText(2)#.encode('latin1')

if not isinstance(text_mpio, unicode): unicode_text_mpio = unicode(text_mpio, 'utf-8')
else: unicode_text_mpio = text_mpio
name_mpio = unicodedata.normalize('NFKD', u"{}".format(unicode_text_mpio)).upper()#.encode('utf-8')

text_dpto = arcpy.GetParameterAsText(3)#.encode('latin1')
if not isinstance(text_dpto, unicode): unicode_text_dpto = unicode(text_dpto, 'utf-8')
else: unicode_text_dpto = text_dpto
name_dpto = unicodedata.normalize('NFKD', u"{}".format(unicode_text_dpto)).upper()

#Año
today = date.today()
year = str(today.year)

# Actualiza título
elementos_layout = arcpy.mapping.ListLayoutElements(mxd, 'TEXT_ELEMENT') 
titulo = elementos_layout[0]
titulo.name = u'Titulo'

name_area = "áreas"#.encode('latin1')
unicode_text_area = unicode(name_area, 'latin1')
area_unicode = unicodedata.normalize('NFKD', u"{}".format(unicode_text_area)).upper()

name_homoge = "homogéneas"
unicode_text_homoge = unicode(name_homoge, 'latin1')
homoge_unicode = unicodedata.normalize('NFKD', u"{}".format(unicode_text_homoge)).upper()

# titulo.text = u'AREAS HOMOGENEAS DE TIERRAS\r\n MUNICIPIO DE {} - {}\r\nAHT {}'.format(name_mpio, name_dpto, year).upper()
titulo.text = u'\xc1REAS HOMOG\xc9NEAS DE TIERRAS\r\n MUNICIPIO DE {} - {}\r\nAHT {}'.format(name_mpio, name_dpto, year).upper()
# titulo.text = u'{} {} DE TIERRAS\r\n MUNICIPIO DE {} - {}\r\nAHT 2024'.format(area_unicode, homoge_unicode,name_mpio, name_dpto).upper().('latin1')


######################Generar resumen de las áreas de cada clase de tierras##############################
# Lista los campos del feature class
fields = [field.name for field in arcpy.ListFields(shp_suelos)]
fields_domains = [field.domain for field in arcpy.ListFields(shp_suelos)]

for kk, campo in enumerate(fields):
    if 'CLASE' in campo:
        name_field_clase = fields[kk]

pos_clase = fields.index(name_field_clase)

if 'has' in fields: 
    name_campo_area = 'has'
    pos_area = fields.index(name_campo_area)
elif 'AREA' in fields: 
    name_campo_area = 'AREA'
    pos_area = fields.index(name_campo_area)
elif 'Area' in fields: 
    name_campo_area = 'Area'
    pos_area = fields.index(name_campo_area)


field_area = fields[pos_area]

#####Sacar resumen estadístico del área por clase######
areas_por_clase = {}
with arcpy.da.SearchCursor(shp_suelos, [name_field_clase, field_area]) as cursor:
    for row in cursor:
        clase = row[0]
        area = row[1]
        if clase not in areas_por_clase:
            areas_por_clase[clase] = 0
        areas_por_clase[clase] += area

#Crear df con info resumen 
df_resumen = pd.DataFrame(list(areas_por_clase.items()), columns=["CLASE", u'AREA (ha)'])

df_resumen['VALOR POTENCIAL'] = df_resumen['CLASE'].map(dic_vp_clases)
df_resumen.insert(df_resumen.columns.get_loc('CLASE') + 1, 'VALOR POTENCIAL', df_resumen.pop('VALOR POTENCIAL'))
df_resumen.iloc[-2:,0] = ['Sin dato','Sin dato']
df_resumen.iloc[-2:,1] = ['ZU', 'CA']

df_resumen.insert(0, 'COLOR', value='')

# text_mpio_copy = str(arcpy.GetParameterAsText(3).encode('latin1'))#.encode('latin1')
normalized_text_mpio = unicodedata.normalize('NFKD', name_mpio).encode('ASCII', 'ignore').upper()

ruta_save_datos_generados = arcpy.GetParameterAsText(4)

# arcpy.AddMessage(u"\n\n{} - {}!\n".format(ruta_save_datos_generados, str(normalized_text_mpio)))
ruta_save_excel = ruta_save_datos_generados + '/' + 'df_LEYENDA_{}.xls'.format(normalized_text_mpio)  #####################################
# ruta_save_excel = "{}/df_LEYENDA_{}.xls".format(ruta_save_datos_generados, normalized_text_mpio.decode('latin1')) #####################################

df_resumen.to_excel(ruta_save_excel, index=False)

mxd.saveACopy(ruta_save_datos_generados + '/' + "AHT_{}.mxd".format(normalized_text_mpio))
arcpy.RefreshActiveView()



# del mxd






