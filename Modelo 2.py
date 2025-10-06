-- SELECCIÓN DE TODOS LOS MATERIALES, SUBMATERIALES Y EXISTENCIAS POR NOMBRE
SELECT MA.descripcion			AS material,
		 SU.descripcion			AS submaterial,
		 EX.nombre_referencia  	AS referencia,
		 EX.unidades				AS unidades
  FROM materiales MA, submateriales SU, existencias EX
 WHERE MA.id_material    = SU.id_material
   AND EX.id_submaterial = SU.id_submaterial;

-- MATERIALES AGRUPADOS. CONTAJE, MÁXIMO, MÍNIMO, MEDIA Y SUMATORIO DE UNIDADES DE MATERIALES
SELECT   material, 
			COUNT(*), 
			MAX(unidades),
			MIN(unidades),
			AVG(unidades),
			SUM(unidades)
  FROM 
(SELECT MA.descripcion			AS material,
		  SU.descripcion			AS submaterial,
		  EX.nombre_referencia  AS referencia,
		  EX.unidades				AS unidades
  FROM materiales MA, submateriales SU, existencias EX
 WHERE MA.id_material    = SU.id_material
   AND EX.id_submaterial = SU.id_submaterial) AS principal
GROUP BY material;

-- SUBMATERIALES AGRUPADOS. CONTAJE, MÁXIMO, MÍNIMO, MEDIA Y SUMATORIO DE UNIDADES DE SUBMATERIALES
SELECT   material, 
			submaterial,
			COUNT(*), 
			MAX(unidades),
			MIN(unidades),
			AVG(unidades),
			SUM(unidades)
  FROM 
(SELECT MA.descripcion			AS material,
		  SU.descripcion			AS submaterial,
		  EX.nombre_referencia  AS referencia,
		  EX.unidades				AS unidades
  FROM materiales MA, submateriales SU, existencias EX
 WHERE MA.id_material    = SU.id_material
   AND EX.id_submaterial = SU.id_submaterial) AS principal
GROUP BY material, submaterial;