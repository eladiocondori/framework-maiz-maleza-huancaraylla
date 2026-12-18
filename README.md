# Framework de detección de maíz y maleza en Huancaraylla

Materiales de investigación de Eladio Abel Condori Malmaceda, Universidad Nacional Mayor de San Marcos.

El framework integra la construcción de un conjunto anotado, el entrenamiento comparativo de YOLO11n, RT-DETR-R18 y Faster R-CNN, y la evaluación interna del candidato. El estudio se delimita a una parcela y una sesión de captura en Huancaraylla.

| Partición | Imágenes | Cajas de maíz | Cajas de maleza |
|---|---:|---:|---:|
| Entrenamiento | 392 | 748 | 5.466 |
| Validación | 93 | 196 | 1.414 |
| Prueba | 71 | 145 | 877 |
| Total | 556 | 1.089 | 7.757 |

## Ejemplos del conjunto de datos

Fotografías de la parcela estudiada en Huancaraylla, tomadas del conjunto de entrenamiento. Se publican en resolución reducida y sin metadatos de ubicación.

| Maíz en campo | Maleza en campo | Maíz y maleza en una misma escena |
|---|---|---|
| ![Plántula de maíz en suelo pedregoso](docs/imagenes/maiz-en-campo.jpg) | ![Maleza de hoja ancha vista desde arriba](docs/imagenes/maleza-en-campo.jpg) | ![Plantas de maíz y maleza en el suelo de la parcela](docs/imagenes/maiz-y-maleza.jpg) |

### Ejemplos con anotaciones

Las cajas azules identifican **maíz** y las naranjas, **maleza**. Las etiquetas provienen de las anotaciones del conjunto de entrenamiento revisadas en CVAT.

| 3 cajas de maíz y 2 de maleza | 2 cajas de maíz y 3 de maleza | 2 cajas de maíz y 5 de maleza |
|---|---|---|
| ![Maíz y maleza etiquetados en IMG-0009](docs/imagenes/img-0009-etiquetada.jpg) | ![Maíz y maleza etiquetados en IMG-0028](docs/imagenes/img-0028-etiquetada.jpg) | ![Maíz y maleza etiquetados en IMG-0087](docs/imagenes/img-0087-etiquetada.jpg) |

- [Tesis de avance, copia pública](docs/Tesis_Framework_Huancaraylla_Copia_Publica.docx)
- [Paper experimental definitivo](docs/Paper_Framework_Huancaraylla_Definitivo.docx)
- [Laboratorios revisados](docs/laboratorios) y [resúmenes de lecturas](docs/lecturas)
- [Configuración del protocolo](configs/protocolo.json) y [configuración YOLO](configs/dataset.yaml)
- [Acceso a los datos](data/README.md) y [estado de resultados](results/README.md)

## Verificar una copia autorizada de los datos

Con Python 3.9 o posterior, ejecuta el verificador con la ruta a la carpeta del conjunto local. El comando comprueba los hashes de las imágenes, la composición de las particiones y los conteos por imagen y clase entre el manifiesto y los formatos YOLO y COCO.

```console
python scripts/verificar_dataset.py RUTA_A_DATASET_PARCELA_1_556
```

La copia pública de la tesis omite las coordenadas exactas de la parcela. Los archivos fuente y el conjunto completo se conservan en el entorno privado del estudio.
