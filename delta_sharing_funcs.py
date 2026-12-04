"""مولّد تلقائياً — مكتبة delta_sharing لـ APL.

مكتبة delta_sharing للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية delta_sharing، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DELTA_SHARING_FUNCS = {
    "فرق_شارينج_بروتوكول_أضف_كدك_ملف": "delta_sharing.protocol.AddCdcFile",
    "فرق_شارينج_بروتوكول_أضف_كدك_ملف_فروم_جسون": "delta_sharing.protocol.AddCdcFile.from_json",
    "فرق_شارينج_بروتوكول_أضف_ملف": "delta_sharing.protocol.AddFile",
    "فرق_شارينج_بروتوكول_أضف_ملف_جلب_تشانج_نوع_كول_قيمة": "delta_sharing.protocol.AddFile.get_change_type_col_value",
    "فرق_شارينج_بروتوكول_أضف_ملف_فروم_جسون": "delta_sharing.protocol.AddFile.from_json",
    "فرق_شارينج_بروتوكول_احذف_ملف": "delta_sharing.protocol.RemoveFile",
    "فرق_شارينج_بروتوكول_احذف_ملف_جلب_تشانج_نوع_كول_قيمة": "delta_sharing.protocol.RemoveFile.get_change_type_col_value",
    "فرق_شارينج_بروتوكول_احذف_ملف_فروم_جسون": "delta_sharing.protocol.RemoveFile.from_json",
    "فرق_شارينج_بروتوكول_بروتوكول": "delta_sharing.protocol.Protocol",
    "فرق_شارينج_بروتوكول_بروتوكول_فروم_جسون": "delta_sharing.protocol.Protocol.from_json",
    "فرق_شارينج_بروتوكول_بريفات_مفتاح_إعداد": "delta_sharing.protocol.PrivateKeyConfig",
    "فرق_شارينج_بروتوكول_تابل": "delta_sharing.protocol.Table",
    "فرق_شارينج_بروتوكول_تابل_فروم_جسون": "delta_sharing.protocol.Table.from_json",
    "فرق_شارينج_بروتوكول_ستشيما": "delta_sharing.protocol.Schema",
    "فرق_شارينج_بروتوكول_ستشيما_فروم_جسون": "delta_sharing.protocol.Schema.from_json",
    "فرق_شارينج_بروتوكول_شار": "delta_sharing.protocol.Share",
    "فرق_شارينج_بروتوكول_شار_فروم_جسون": "delta_sharing.protocol.Share.from_json",
    "فرق_شارينج_بروتوكول_فرق_شارينج_بروفيل": "delta_sharing.protocol.DeltaSharingProfile",
    "فرق_شارينج_بروتوكول_فرق_شارينج_بروفيل_اقرأ_فروم_ملف": "delta_sharing.protocol.DeltaSharingProfile.read_from_file",
    "فرق_شارينج_بروتوكول_فرق_شارينج_بروفيل_فروم_جسون": "delta_sharing.protocol.DeltaSharingProfile.from_json",
    "فرق_شارينج_بروتوكول_فورمات": "delta_sharing.protocol.Format",
    "فرق_شارينج_بروتوكول_فورمات_فروم_جسون": "delta_sharing.protocol.Format.from_json",
    "فرق_شارينج_بروتوكول_كدف_خيارات": "delta_sharing.protocol.CdfOptions",
    "فرق_شارينج_بروتوكول_ملف_اكتيون": "delta_sharing.protocol.FileAction",
    "فرق_شارينج_بروتوكول_ملف_اكتيون_جلب_تشانج_نوع_كول_قيمة": "delta_sharing.protocol.FileAction.get_change_type_col_value",
    "فرق_شارينج_بروتوكول_ملف_اكتيون_فروم_جسون": "delta_sharing.protocol.FileAction.from_json",
    "فرق_شارينج_بروتوكول_ميتاداتا": "delta_sharing.protocol.Metadata",
    "فرق_شارينج_بروتوكول_ميتاداتا_فروم_جسون": "delta_sharing.protocol.Metadata.from_json",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير": "delta_sharing.reader.DeltaSharingReader",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير_إلى_ارو": "delta_sharing.reader.DeltaSharingReader.to_arrow",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير_إلى_بانداس": "delta_sharing.reader.DeltaSharingReader.to_pandas",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير_إلى_ريكورد_باتش_ريدير": "delta_sharing.reader.DeltaSharingReader.to_record_batch_reader",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير_إلى_ريكورد_باتشيس": "delta_sharing.reader.DeltaSharingReader.to_record_batches",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير_تابل_تشانجيس_إلى_ارو": "delta_sharing.reader.DeltaSharingReader.table_changes_to_arrow",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير_تابل_تشانجيس_إلى_بانداس": "delta_sharing.reader.DeltaSharingReader.table_changes_to_pandas",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير_تابل_تشانجيس_إلى_ريكورد_باتش_ريدير": "delta_sharing.reader.DeltaSharingReader.table_changes_to_record_batch_reader",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير_تابل_تشانجيس_إلى_ريكورد_باتشيس": "delta_sharing.reader.DeltaSharingReader.table_changes_to_record_batches",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير_جسون_محمول_هينتس": "delta_sharing.reader.DeltaSharingReader.jsonPredicateHints",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير_حد": "delta_sharing.reader.DeltaSharingReader.limit",
    "فرق_شارينج_ريدير_فرق_شارينج_ريدير_محمول_هينتس": "delta_sharing.reader.DeltaSharingReader.predicateHints",
    "فرق_شارينج_ريست_كلينت_إعادة_محاولة_ويث_أسّي_باكوف": "delta_sharing.rest_client.retry_with_exponential_backoff",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت": "delta_sharing.rest_client.DataSharingRestClient",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_أغلق": "delta_sharing.rest_client.DataSharingRestClient.close",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_احذف_شارينج_كابابيليتيس_هيدير": "delta_sharing.rest_client.DataSharingRestClient.remove_sharing_capabilities_header",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_احذف_فرق_فورمات_هيدير": "delta_sharing.rest_client.DataSharingRestClient.remove_delta_format_header",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_اوتوريسولف_كويري_فورمات": "delta_sharing.rest_client.DataSharingRestClient.autoresolve_query_format",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_ضبط_شارينج_كابابيليتيس_هيدير": "delta_sharing.rest_client.DataSharingRestClient.set_sharing_capabilities_header",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_ضبط_فرق_فورمات_هيدير": "delta_sharing.rest_client.DataSharingRestClient.set_delta_format_header",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_تابل_تشانجيس": "delta_sharing.rest_client.DataSharingRestClient.list_table_changes",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_تابليس": "delta_sharing.rest_client.DataSharingRestClient.list_tables",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_ستشيماس": "delta_sharing.rest_client.DataSharingRestClient.list_schemas",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_شاريس": "delta_sharing.rest_client.DataSharingRestClient.list_shares",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_فيليس_ين_تابل": "delta_sharing.rest_client.DataSharingRestClient.list_files_in_table",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_كل_تابليس": "delta_sharing.rest_client.DataSharingRestClient.list_all_tables",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_كويري_تابل_فيرسيون": "delta_sharing.rest_client.DataSharingRestClient.query_table_version",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_كويري_تابل_ميتاداتا": "delta_sharing.rest_client.DataSharingRestClient.query_table_metadata",
    "فرق_شارينج_ريست_كلينت_قائمة_تابل_تشانجيس_ريسبونس": "delta_sharing.rest_client.ListTableChangesResponse",
    "فرق_شارينج_ريست_كلينت_قائمة_تابليس_ريسبونس": "delta_sharing.rest_client.ListTablesResponse",
    "فرق_شارينج_ريست_كلينت_قائمة_ستشيماس_ريسبونس": "delta_sharing.rest_client.ListSchemasResponse",
    "فرق_شارينج_ريست_كلينت_قائمة_شاريس_ريسبونس": "delta_sharing.rest_client.ListSharesResponse",
    "فرق_شارينج_ريست_كلينت_قائمة_فيليس_ين_تابل_ريسبونس": "delta_sharing.rest_client.ListFilesInTableResponse",
    "فرق_شارينج_ريست_كلينت_قائمة_كل_تابليس_ريسبونس": "delta_sharing.rest_client.ListAllTablesResponse",
    "فرق_شارينج_ريست_كلينت_كويري_تابل_فيرسيون_ريسبونس": "delta_sharing.rest_client.QueryTableVersionResponse",
    "فرق_شارينج_ريست_كلينت_كويري_تابل_ميتاداتا_ريسبونس": "delta_sharing.rest_client.QueryTableMetadataResponse",
    "فرق_شارينج_فاك_تشيكبوينت_جلب_فاك_تشيكبوينت_بيت_اري": "delta_sharing.fake_checkpoint.get_fake_checkpoint_byte_array",
    "فرق_شارينج_فرق_شارينج_تابل_تشانجيس": "delta_sharing.delta_sharing.TableChanges",
    "فرق_شارينج_فرق_شارينج_تابل_تشانجيس_إلى_ارو": "delta_sharing.delta_sharing.TableChanges.to_arrow",
    "فرق_شارينج_فرق_شارينج_تابل_تشانجيس_إلى_بانداس": "delta_sharing.delta_sharing.TableChanges.to_pandas",
    "فرق_شارينج_فرق_شارينج_تابل_تشانجيس_إلى_ريكورد_باتش_ريدير": "delta_sharing.delta_sharing.TableChanges.to_record_batch_reader",
    "فرق_شارينج_فرق_شارينج_تابل_تشانجيس_إلى_ريكورد_باتشيس": "delta_sharing.delta_sharing.TableChanges.to_record_batches",
    "فرق_شارينج_فرق_شارينج_تابل_تشانجيس_إلى_سبارك": "delta_sharing.delta_sharing.TableChanges.to_spark",
    "فرق_شارينج_فرق_شارينج_تابل_سنابشوت": "delta_sharing.delta_sharing.TableSnapshot",
    "فرق_شارينج_فرق_شارينج_تابل_سنابشوت_إلى_ارو": "delta_sharing.delta_sharing.TableSnapshot.to_arrow",
    "فرق_شارينج_فرق_شارينج_تابل_سنابشوت_إلى_بانداس": "delta_sharing.delta_sharing.TableSnapshot.to_pandas",
    "فرق_شارينج_فرق_شارينج_تابل_سنابشوت_إلى_ريكورد_باتش_ريدير": "delta_sharing.delta_sharing.TableSnapshot.to_record_batch_reader",
    "فرق_شارينج_فرق_شارينج_تابل_سنابشوت_إلى_ريكورد_باتشيس": "delta_sharing.delta_sharing.TableSnapshot.to_record_batches",
    "فرق_شارينج_فرق_شارينج_تابل_سنابشوت_إلى_سبارك": "delta_sharing.delta_sharing.TableSnapshot.to_spark",
    "فرق_شارينج_فرق_شارينج_جلب_تابل_بروتوكول": "delta_sharing.delta_sharing.get_table_protocol",
    "فرق_شارينج_فرق_شارينج_جلب_تابل_فيرسيون": "delta_sharing.delta_sharing.get_table_version",
    "فرق_شارينج_فرق_شارينج_جلب_تابل_ميتاداتا": "delta_sharing.delta_sharing.get_table_metadata",
    "فرق_شارينج_فرق_شارينج_حمّل_اس_ارو": "delta_sharing.delta_sharing.load_as_arrow",
    "فرق_شارينج_فرق_شارينج_حمّل_اس_بانداس": "delta_sharing.delta_sharing.load_as_pandas",
    "فرق_شارينج_فرق_شارينج_حمّل_اس_سبارك": "delta_sharing.delta_sharing.load_as_spark",
    "فرق_شارينج_فرق_شارينج_حمّل_تابل_تشانجيس_اس_ارو": "delta_sharing.delta_sharing.load_table_changes_as_arrow",
    "فرق_شارينج_فرق_شارينج_حمّل_تابل_تشانجيس_اس_بانداس": "delta_sharing.delta_sharing.load_table_changes_as_pandas",
    "فرق_شارينج_فرق_شارينج_حمّل_تابل_تشانجيس_اس_سبارك": "delta_sharing.delta_sharing.load_table_changes_as_spark",
    "فرق_شارينج_فرق_شارينج_شارينج_كلينت": "delta_sharing.delta_sharing.SharingClient",
    "فرق_شارينج_فرق_شارينج_شارينج_كلينت_تابل": "delta_sharing.delta_sharing.SharingClient.table",
    "فرق_شارينج_فرق_شارينج_شارينج_كلينت_قائمة_تابليس": "delta_sharing.delta_sharing.SharingClient.list_tables",
    "فرق_شارينج_فرق_شارينج_شارينج_كلينت_قائمة_ستشيماس": "delta_sharing.delta_sharing.SharingClient.list_schemas",
    "فرق_شارينج_فرق_شارينج_شارينج_كلينت_قائمة_شاريس": "delta_sharing.delta_sharing.SharingClient.list_shares",
    "فرق_شارينج_فرق_شارينج_شارينج_كلينت_قائمة_كل_تابليس": "delta_sharing.delta_sharing.SharingClient.list_all_tables",
    "فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل": "delta_sharing.delta_sharing.DeltaSharingTable",
    "فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_إلى_ارو": "delta_sharing.delta_sharing.DeltaSharingTable.to_arrow",
    "فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_إلى_بانداس": "delta_sharing.delta_sharing.DeltaSharingTable.to_pandas",
    "فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_إلى_ريكورد_باتش_ريدير": "delta_sharing.delta_sharing.DeltaSharingTable.to_record_batch_reader",
    "فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_إلى_ريكورد_باتشيس": "delta_sharing.delta_sharing.DeltaSharingTable.to_record_batches",
    "فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_إلى_سبارك": "delta_sharing.delta_sharing.DeltaSharingTable.to_spark",
    "فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_بروتوكول": "delta_sharing.delta_sharing.DeltaSharingTable.protocol",
    "فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_تشانجيس": "delta_sharing.delta_sharing.DeltaSharingTable.changes",
    "فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_سنابشوت": "delta_sharing.delta_sharing.DeltaSharingTable.snapshot",
    "فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_فيرسيون": "delta_sharing.delta_sharing.DeltaSharingTable.version",
    "فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_ميتاداتا": "delta_sharing.delta_sharing.DeltaSharingTable.metadata",
    "فرق_شارينج_كونفيرتير_إلى_ارو_ستشيما": "delta_sharing.converter.to_arrow_schema",
    "فرق_شارينج_كونفيرتير_إلى_ارو_نوع": "delta_sharing.converter.to_arrow_type",
    "فرق_شارينج_كونفيرتير_إلى_كونفيرتير": "delta_sharing.converter.to_converter",
    "فرق_شارينج_كونفيرتير_إلى_كونفيرتيرس": "delta_sharing.converter.to_converters",
    "فرق_شارينج_كونفيرتير_جلب_يمبتي_تابل": "delta_sharing.converter.get_empty_table",
}

DELTA_SHARING_CONSTS = {
    "فرق_شارينج_بروتوكول_بروتوكول_كورينت": "delta_sharing.protocol.Protocol.CURRENT",
    "فرق_شارينج_بروتوكول_فرق_شارينج_بروفيل_كورينت": "delta_sharing.protocol.DeltaSharingProfile.CURRENT",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_AND_باركويت_ريسبونس_فورمات": "delta_sharing.rest_client.DataSharingRestClient.DELTA_AND_PARQUET_RESPONSE_FORMAT",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_CDF_ريدير_فيتوريس": "delta_sharing.rest_client.DataSharingRestClient.DELTA_CDF_READER_FEATURES",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_TABLE_فيرسيون_هيدير": "delta_sharing.rest_client.DataSharingRestClient.DELTA_TABLE_VERSION_HEADER",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_ريسبونس_فورمات": "delta_sharing.rest_client.DataSharingRestClient.DELTA_RESPONSE_FORMAT",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_سنابشوت_ريدير_فيتوريس": "delta_sharing.rest_client.DataSharingRestClient.DELTA_SNAPSHOT_READER_FEATURES",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_فورمات": "delta_sharing.rest_client.DataSharingRestClient.DELTA_FORMAT",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_USER_AGENT": "delta_sharing.rest_client.DataSharingRestClient.USER_AGENT",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_باركويت_فورمات": "delta_sharing.rest_client.DataSharingRestClient.PARQUET_FORMAT",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_فيرسيونليس_CDF": "delta_sharing.rest_client.DataSharingRestClient.VERSIONLESS_CDF",
    "فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_كابابيليتيس_هيدير": "delta_sharing.rest_client.DataSharingRestClient.CAPABILITIES_HEADER",
    "فرق_شارينج_فاك_تشيكبوينت_FAKE_تشيكبوينت_B64_ينكوديد": "delta_sharing.fake_checkpoint.FAKE_CHECKPOINT_B64_ENCODED",
}

IMPORT_MODULES = ['delta_sharing', 'delta_sharing.converter', 'delta_sharing.delta_sharing', 'delta_sharing.fake_checkpoint', 'delta_sharing.protocol', 'delta_sharing.reader', 'delta_sharing.rest_client']
IMPORT_CHECK = r"(?<![\w.])(?:delta_sharing)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DELTA_SHARING_HELP = [
    "# delta_sharing - مكتبة delta_sharing للغة APL",
]

_DELTA_SHARING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _delta_sharing_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DELTA_SHARING_CONSTS:
        return DELTA_SHARING_CONSTS[word]
    if word in DELTA_SHARING_FUNCS:
        return DELTA_SHARING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DELTA_SHARING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DELTA_SHARING_TOKEN.sub(_delta_sharing_replace, text)
