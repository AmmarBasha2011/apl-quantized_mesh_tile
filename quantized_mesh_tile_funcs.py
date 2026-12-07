"""مولّد تلقائياً — مكتبة quantized_mesh_tile لـ APL.

مكتبة quantized_mesh_tile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية quantized_mesh_tile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUANTIZED_MESH_TILE_FUNCS = {
    "كوانتيزيد_ميش_تيل_بسفير_باوندينج_سفير": "quantized_mesh_tile.bbsphere.BoundingSphere",
    "كوانتيزيد_ميش_تيل_بسفير_باوندينج_سفير_فروم_بوينتس": "quantized_mesh_tile.bbsphere.BoundingSphere.fromPoints",
    "كوانتيزيد_ميش_تيل_توبولوجي_تيرين_توبولوجي": "quantized_mesh_tile.topology.TerrainTopology",
    "كوانتيزيد_ميش_تيل_توبولوجي_تيرين_توبولوجي_أضف_جيوميتريس": "quantized_mesh_tile.topology.TerrainTopology.addGeometries",
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل": "quantized_mesh_tile.terrain.TerrainTile",
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_إلى_بايتات_IO": "quantized_mesh_tile.terrain.TerrainTile.toBytesIO",
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_إلى_ملف": "quantized_mesh_tile.terrain.TerrainTile.toFile",
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_جلب_تريانجليس_كورديناتيس": "quantized_mesh_tile.terrain.TerrainTile.getTrianglesCoordinates",
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_جلب_فيرتيسيس_كورديناتيس": "quantized_mesh_tile.terrain.TerrainTile.getVerticesCoordinates",
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_جلب_كونتينت_نوع": "quantized_mesh_tile.terrain.TerrainTile.getContentType",
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_فروم_بايتات_IO": "quantized_mesh_tile.terrain.TerrainTile.fromBytesIO",
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_فروم_تيرين_توبولوجي": "quantized_mesh_tile.terrain.TerrainTile.fromTerrainTopology",
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_فروم_ملف": "quantized_mesh_tile.terrain.TerrainTile.fromFile",
    "كوانتيزيد_ميش_تيل_تيرين_ليرب": "quantized_mesh_tile.terrain.lerp",
    "كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك": "quantized_mesh_tile.global_geodetic.GlobalGeodetic",
    "كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_بيكسيلس_إلى_تيل": "quantized_mesh_tile.global_geodetic.GlobalGeodetic.PixelsToTile",
    "كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_تيل_باوندس": "quantized_mesh_tile.global_geodetic.GlobalGeodetic.TileBounds",
    "كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_تيل_لات_لون_باوندس": "quantized_mesh_tile.global_geodetic.GlobalGeodetic.TileLatLonBounds",
    "كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_جلب_رقم_من_X_تيليس_عند_زوم": "quantized_mesh_tile.global_geodetic.GlobalGeodetic.GetNumberOfXTilesAtZoom",
    "كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_جلب_رقم_من_Y_تيليس_عند_زوم": "quantized_mesh_tile.global_geodetic.GlobalGeodetic.GetNumberOfYTilesAtZoom",
    "كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_ريسولوتيون": "quantized_mesh_tile.global_geodetic.GlobalGeodetic.Resolution",
    "كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_زوم_فور_بيكسيل_حجم": "quantized_mesh_tile.global_geodetic.GlobalGeodetic.ZoomForPixelSize",
    "كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_لون_لات_إلى_بيكسيلس": "quantized_mesh_tile.global_geodetic.GlobalGeodetic.LonLatToPixels",
    "كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_جلوبال_جيوديتيك_لون_لات_إلى_تيل": "quantized_mesh_tile.global_geodetic.GlobalGeodetic.LonLatToTile",
    "كوانتيزيد_ميش_تيل_ديكود": "quantized_mesh_tile.decode",
    "كوانتيزيد_ميش_تيل_كارتيسيان_3_د_أضف": "quantized_mesh_tile.cartesian3d.add",
    "كوانتيزيد_ميش_تيل_كارتيسيان_3_د_ديستانك": "quantized_mesh_tile.cartesian3d.distance",
    "كوانتيزيد_ميش_تيل_كارتيسيان_3_د_ديستانك_سكواريد": "quantized_mesh_tile.cartesian3d.distanceSquared",
    "كوانتيزيد_ميش_تيل_كارتيسيان_3_د_سوبتراكت": "quantized_mesh_tile.cartesian3d.subtract",
    "كوانتيزيد_ميش_تيل_كارتيسيان_3_د_ماجنيتود": "quantized_mesh_tile.cartesian3d.magnitude",
    "كوانتيزيد_ميش_تيل_كارتيسيان_3_د_ماجنيتود_سكواريد": "quantized_mesh_tile.cartesian3d.magnitudeSquared",
    "كوانتيزيد_ميش_تيل_كارتيسيان_3_د_مولتيبلي_حسب_سكالار": "quantized_mesh_tile.cartesian3d.multiplyByScalar",
    "كوانتيزيد_ميش_تيل_كارتيسيان_3_د_نورماليز": "quantized_mesh_tile.cartesian3d.normalize",
    "كوانتيزيد_ميش_تيل_له_يسيف_له2يسيف": "quantized_mesh_tile.llh_ecef.LLH2ECEF",
    "كوانتيزيد_ميش_تيل_له_يسيف_يسيف2له": "quantized_mesh_tile.llh_ecef.ECEF2LLH",
    "كوانتيزيد_ميش_تيل_هوريزون_وكلوسيون_بوينت_فروم_بوينتس": "quantized_mesh_tile.horizon_occlusion_point.fromPoints",
    "كوانتيزيد_ميش_تيل_هوريزون_وكلوسيون_بوينت_كومبوت_ماجنيتود": "quantized_mesh_tile.horizon_occlusion_point.computeMagnitude",
    "كوانتيزيد_ميش_تيل_وتيلس_إلى_سنورم": "quantized_mesh_tile.utils.toSnorm",
    "كوانتيزيد_ميش_تيل_وتيلس_اطوِ_ينتو_تريانجليس": "quantized_mesh_tile.utils.collapseIntoTriangles",
    "كوانتيزيد_ميش_تيل_وتيلس_باك_ينتري": "quantized_mesh_tile.utils.packEntry",
    "كوانتيزيد_ميش_تيل_وتيلس_باك_ينديسيس": "quantized_mesh_tile.utils.packIndices",
    "كوانتيزيد_ميش_تيل_وتيلس_تريانجل_اري": "quantized_mesh_tile.utils.triangleArea",
    "كوانتيزيد_ميش_تيل_وتيلس_جزيب_ملف_وبجيكت": "quantized_mesh_tile.utils.gzipFileObject",
    "كوانتيزيد_ميش_تيل_وتيلس_ديكود_ينديسيس": "quantized_mesh_tile.utils.decodeIndices",
    "كوانتيزيد_ميش_تيل_وتيلس_زيج_زاج_ديكود": "quantized_mesh_tile.utils.zigZagDecode",
    "كوانتيزيد_ميش_تيل_وتيلس_زيج_زاج_ينكود": "quantized_mesh_tile.utils.zigZagEncode",
    "كوانتيزيد_ميش_تيل_وتيلس_سيجن_نوت_زيرو": "quantized_mesh_tile.utils.signNotZero",
    "كوانتيزيد_ميش_تيل_وتيلس_سينترويد": "quantized_mesh_tile.utils.centroid",
    "كوانتيزيد_ميش_تيل_وتيلس_فروم_سنورم": "quantized_mesh_tile.utils.fromSnorm",
    "كوانتيزيد_ميش_تيل_وتيلس_قيّد": "quantized_mesh_tile.utils.clamp",
    "كوانتيزيد_ميش_تيل_وتيلس_كومبوت_نورمالس": "quantized_mesh_tile.utils.computeNormals",
    "كوانتيزيد_ميش_تيل_وتيلس_وكت_ديكود": "quantized_mesh_tile.utils.octDecode",
    "كوانتيزيد_ميش_تيل_وتيلس_وكت_ينكود": "quantized_mesh_tile.utils.octEncode",
    "كوانتيزيد_ميش_تيل_وتيلس_ونباك_ينتري": "quantized_mesh_tile.utils.unpackEntry",
    "كوانتيزيد_ميش_تيل_وتيلس_ونجزيب_ملف_وبجيكت": "quantized_mesh_tile.utils.ungzipFileObject",
    "كوانتيزيد_ميش_تيل_وتيلس_ينكود_ينديسيس": "quantized_mesh_tile.utils.encodeIndices",
    "كوانتيزيد_ميش_تيل_يكسيبتيونس_تيرين_تيل_خطأ": "quantized_mesh_tile.exceptions.TerrainTileError",
    "كوانتيزيد_ميش_تيل_يكسيبتيونس_ميسينج_ديمينسيون_خطأ": "quantized_mesh_tile.exceptions.MissingDimensionError",
    "كوانتيزيد_ميش_تيل_يكسيبتيونس_ينفاليد_جيوميتري_خطأ": "quantized_mesh_tile.exceptions.InvalidGeometryError",
    "كوانتيزيد_ميش_تيل_ينكود": "quantized_mesh_tile.encode",
}

QUANTIZED_MESH_TILE_CONSTS = {
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_MAX": "quantized_mesh_tile.terrain.TerrainTile.MAX",
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_MIN": "quantized_mesh_tile.terrain.TerrainTile.MIN",
    "كوانتيزيد_ميش_تيل_تيرين_تيرين_تيل_بيتيسبليت": "quantized_mesh_tile.terrain.TerrainTile.BYTESPLIT",
    "كوانتيزيد_ميش_تيل_تيرين_تيليبكس": "quantized_mesh_tile.terrain.TILEPXS",
    "كوانتيزيد_ميش_تيل_جلوبال_جيوديتيك_ماكسزومليفيل": "quantized_mesh_tile.global_geodetic.MAXZOOMLEVEL",
    "كوانتيزيد_ميش_تيل_وتيلس_يبسيلون6": "quantized_mesh_tile.utils.EPSILON6",
}

IMPORT_MODULES = ['quantized_mesh_tile', 'quantized_mesh_tile.bbsphere', 'quantized_mesh_tile.cartesian3d', 'quantized_mesh_tile.exceptions', 'quantized_mesh_tile.global_geodetic', 'quantized_mesh_tile.horizon_occlusion_point', 'quantized_mesh_tile.llh_ecef', 'quantized_mesh_tile.terrain', 'quantized_mesh_tile.topology', 'quantized_mesh_tile.utils']
IMPORT_CHECK = r"(?<![\w.])(?:quantized_mesh_tile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUANTIZED_MESH_TILE_HELP = [
    "# quantized_mesh_tile - مكتبة quantized_mesh_tile للغة APL",
]

_QUANTIZED_MESH_TILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _quantized_mesh_tile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUANTIZED_MESH_TILE_CONSTS:
        return QUANTIZED_MESH_TILE_CONSTS[word]
    if word in QUANTIZED_MESH_TILE_FUNCS:
        return QUANTIZED_MESH_TILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUANTIZED_MESH_TILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUANTIZED_MESH_TILE_TOKEN.sub(_quantized_mesh_tile_replace, text)
