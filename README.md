# مكتبة quantized_mesh_tile للغة APL

مكتبة quantized_mesh_tile للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `quantized_mesh_tile`.

## التثبيت

```
عمار مكتبة تحميل quantized_mesh_tile
```

أو من داخل مشروعك:

```apl
استورد quantized_mesh_tile
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `quantized_mesh_tile`، فلازم تكون متسطبة:

```
pip install quantized-mesh-tile
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 60، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوانتيزيد_ميش_تيل_بسفير_باوندينج_سفير` | `quantized_mesh_tile.bbsphere.BoundingSphere` | دالة |
| `كوانتيزيد_ميش_تيل_بسفير_باوندينج_سفير_فروم_بوينتس` | `quantized_mesh_tile.bbsphere.BoundingSphere.fromPoints` | دالة |
| `كوانتيزيد_ميش_تيل_توبولوجي_تيرين_توبولوجي` | `quantized_mesh_tile.topology.TerrainTopology` | دالة |
| `كوانتيزيد_ميش_تيل_توبولوجي_تيرين_توبولوجي_أضف_جيوميتريس` | `quantized_mesh_tile.topology.TerrainTopology.addGeometries` | دالة |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل` | `quantized_mesh_tile.terrain.TerrainTile` | دالة |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_إلى_بايتات_IO` | `quantized_mesh_tile.terrain.TerrainTile.toBytesIO` | دالة |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_إلى_ملف` | `quantized_mesh_tile.terrain.TerrainTile.toFile` | دالة |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_جلب_تريانجليس_كورديناتيس` | `quantized_mesh_tile.terrain.TerrainTile.getTrianglesCoordinates` | دالة |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_جلب_فيرتيسيس_كورديناتيس` | `quantized_mesh_tile.terrain.TerrainTile.getVerticesCoordinates` | دالة |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_جلب_كونتينت_نوع` | `quantized_mesh_tile.terrain.TerrainTile.getContentType` | دالة |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_فروم_بايتات_IO` | `quantized_mesh_tile.terrain.TerrainTile.fromBytesIO` | دالة |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_فروم_تيرين_توبولوجي` | `quantized_mesh_tile.terrain.TerrainTile.fromTerrainTopology` | دالة |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_فروم_ملف` | `quantized_mesh_tile.terrain.TerrainTile.fromFile` | دالة |
| `كوانتيزيد_ميش_تيل_تيرين_ليرب` | `quantized_mesh_tile.terrain.lerp` | دالة |
| `كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك` | `quantized_mesh_tile.global_geodetic.GlobalGeodetic` | دالة |
| `كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_بيكسيلس_إلى_تيل` | `quantized_mesh_tile.global_geodetic.GlobalGeodetic.PixelsToTile` | دالة |
| `كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_تيل_باوندس` | `quantized_mesh_tile.global_geodetic.GlobalGeodetic.TileBounds` | دالة |
| `كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_تيل_لات_لون_باوندس` | `quantized_mesh_tile.global_geodetic.GlobalGeodetic.TileLatLonBounds` | دالة |
| `كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_جلب_رقم_من_X_تيليس_عند_زوم` | `quantized_mesh_tile.global_geodetic.GlobalGeodetic.GetNumberOfXTilesAtZoom` | دالة |
| `كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_جلب_رقم_من_Y_تيليس_عند_زوم` | `quantized_mesh_tile.global_geodetic.GlobalGeodetic.GetNumberOfYTilesAtZoom` | دالة |
| `كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_ريسولوتيون` | `quantized_mesh_tile.global_geodetic.GlobalGeodetic.Resolution` | دالة |
| `كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_زوم_فور_بيكسيل_حجم` | `quantized_mesh_tile.global_geodetic.GlobalGeodetic.ZoomForPixelSize` | دالة |
| `كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_لون_لات_إلى_بيكسيلس` | `quantized_mesh_tile.global_geodetic.GlobalGeodetic.LonLatToPixels` | دالة |
| `كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_لون_لات_إلى_تيل` | `quantized_mesh_tile.global_geodetic.GlobalGeodetic.LonLatToTile` | دالة |
| `كوانتيزيد_ميش_تيل_ديكود` | `quantized_mesh_tile.decode` | دالة |
| `كوانتيزيد_ميش_تيل_كارتيسيان_3_د_أضف` | `quantized_mesh_tile.cartesian3d.add` | دالة |
| `كوانتيزيد_ميش_تيل_كارتيسيان_3_د_ديستانك` | `quantized_mesh_tile.cartesian3d.distance` | دالة |
| `كوانتيزيد_ميش_تيل_كارتيسيان_3_د_ديستانك_سكواريد` | `quantized_mesh_tile.cartesian3d.distanceSquared` | دالة |
| `كوانتيزيد_ميش_تيل_كارتيسيان_3_د_سوبتراكت` | `quantized_mesh_tile.cartesian3d.subtract` | دالة |
| `كوانتيزيد_ميش_تيل_كارتيسيان_3_د_ماجنيتود` | `quantized_mesh_tile.cartesian3d.magnitude` | دالة |
| `كوانتيزيد_ميش_تيل_كارتيسيان_3_د_ماجنيتود_سكواريد` | `quantized_mesh_tile.cartesian3d.magnitudeSquared` | دالة |
| `كوانتيزيد_ميش_تيل_كارتيسيان_3_د_مولتيبلي_حسب_سكالار` | `quantized_mesh_tile.cartesian3d.multiplyByScalar` | دالة |
| `كوانتيزيد_ميش_تيل_كارتيسيان_3_د_نورماليز` | `quantized_mesh_tile.cartesian3d.normalize` | دالة |
| `كوانتيزيد_ميش_تيل_له_يسيف_له2يسيف` | `quantized_mesh_tile.llh_ecef.LLH2ECEF` | دالة |
| `كوانتيزيد_ميش_تيل_له_يسيف_يسيف2له` | `quantized_mesh_tile.llh_ecef.ECEF2LLH` | دالة |
| `كوانتيزيد_ميش_تيل_هوريزون_وكلوسيون_بوينت_فروم_بوينتس` | `quantized_mesh_tile.horizon_occlusion_point.fromPoints` | دالة |
| `كوانتيزيد_ميش_تيل_هوريزون_وكلوسيون_بوينت_كومبوت_ماجنيتود` | `quantized_mesh_tile.horizon_occlusion_point.computeMagnitude` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_إلى_سنورم` | `quantized_mesh_tile.utils.toSnorm` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_اطوِ_ينتو_تريانجليس` | `quantized_mesh_tile.utils.collapseIntoTriangles` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_باك_ينتري` | `quantized_mesh_tile.utils.packEntry` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_باك_ينديسيس` | `quantized_mesh_tile.utils.packIndices` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_تريانجل_اري` | `quantized_mesh_tile.utils.triangleArea` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_جزيب_ملف_وبجيكت` | `quantized_mesh_tile.utils.gzipFileObject` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_ديكود_ينديسيس` | `quantized_mesh_tile.utils.decodeIndices` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_زيج_زاج_ديكود` | `quantized_mesh_tile.utils.zigZagDecode` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_زيج_زاج_ينكود` | `quantized_mesh_tile.utils.zigZagEncode` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_سيجن_نوت_زيرو` | `quantized_mesh_tile.utils.signNotZero` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_سينترويد` | `quantized_mesh_tile.utils.centroid` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_فروم_سنورم` | `quantized_mesh_tile.utils.fromSnorm` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_قيّد` | `quantized_mesh_tile.utils.clamp` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_كومبوت_نورمالس` | `quantized_mesh_tile.utils.computeNormals` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_وكت_ديكود` | `quantized_mesh_tile.utils.octDecode` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_وكت_ينكود` | `quantized_mesh_tile.utils.octEncode` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_ونباك_ينتري` | `quantized_mesh_tile.utils.unpackEntry` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_ونجزيب_ملف_وبجيكت` | `quantized_mesh_tile.utils.ungzipFileObject` | دالة |
| `كوانتيزيد_ميش_تيل_وتيلس_ينكود_ينديسيس` | `quantized_mesh_tile.utils.encodeIndices` | دالة |
| `كوانتيزيد_ميش_تيل_يكسيبتيونس_تيرين_تيل_خطأ` | `quantized_mesh_tile.exceptions.TerrainTileError` | دالة |
| `كوانتيزيد_ميش_تيل_يكسيبتيونس_ميسينج_ديمينسيون_خطأ` | `quantized_mesh_tile.exceptions.MissingDimensionError` | دالة |
| `كوانتيزيد_ميش_تيل_يكسيبتيونس_ينفاليد_جيوميتري_خطأ` | `quantized_mesh_tile.exceptions.InvalidGeometryError` | دالة |
| `كوانتيزيد_ميش_تيل_ينكود` | `quantized_mesh_tile.encode` | دالة |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_MAX` | `quantized_mesh_tile.terrain.TerrainTile.MAX` | ثابت |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_MIN` | `quantized_mesh_tile.terrain.TerrainTile.MIN` | ثابت |
| `كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_بيتيسبليت` | `quantized_mesh_tile.terrain.TerrainTile.BYTESPLIT` | ثابت |
| `كوانتيزيد_ميش_تيل_تيرين_تيليبكس` | `quantized_mesh_tile.terrain.TILEPXS` | ثابت |
| `كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_ماكسزومليفيل` | `quantized_mesh_tile.global_geodetic.MAXZOOMLEVEL` | ثابت |
| `كوانتيزيد_ميش_تيل_وتيلس_يبسيلون6` | `quantized_mesh_tile.utils.EPSILON6` | ثابت |
