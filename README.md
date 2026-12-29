Last updated: 2026-12-04

# مكتبة delta_sharing للغة APL

مكتبة delta_sharing للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `delta_sharing`.

## التثبيت

```
عمار مكتبة تحميل delta_sharing
```

أو من داخل مشروعك:

```apl
استورد delta_sharing
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `delta_sharing`، فلازم تكون متسطبة:

```
pip install delta-sharing
```

## الكلمات اللي بتضيفها

**121 عنصراً عربياً** (الدوال: 108، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فرق_شارينج_بروتوكول_أضف_كدك_ملف` | `delta_sharing.protocol.AddCdcFile` | دالة |
| `فرق_شارينج_بروتوكول_أضف_كدك_ملف_فروم_جسون` | `delta_sharing.protocol.AddCdcFile.from_json` | دالة |
| `فرق_شارينج_بروتوكول_أضف_ملف` | `delta_sharing.protocol.AddFile` | دالة |
| `فرق_شارينج_بروتوكول_أضف_ملف_جلب_تشانج_نوع_كول_قيمة` | `delta_sharing.protocol.AddFile.get_change_type_col_value` | دالة |
| `فرق_شارينج_بروتوكول_أضف_ملف_فروم_جسون` | `delta_sharing.protocol.AddFile.from_json` | دالة |
| `فرق_شارينج_بروتوكول_احذف_ملف` | `delta_sharing.protocol.RemoveFile` | دالة |
| `فرق_شارينج_بروتوكول_احذف_ملف_جلب_تشانج_نوع_كول_قيمة` | `delta_sharing.protocol.RemoveFile.get_change_type_col_value` | دالة |
| `فرق_شارينج_بروتوكول_احذف_ملف_فروم_جسون` | `delta_sharing.protocol.RemoveFile.from_json` | دالة |
| `فرق_شارينج_بروتوكول_بروتوكول` | `delta_sharing.protocol.Protocol` | دالة |
| `فرق_شارينج_بروتوكول_بروتوكول_فروم_جسون` | `delta_sharing.protocol.Protocol.from_json` | دالة |
| `فرق_شارينج_بروتوكول_بريفات_مفتاح_إعداد` | `delta_sharing.protocol.PrivateKeyConfig` | دالة |
| `فرق_شارينج_بروتوكول_تابل` | `delta_sharing.protocol.Table` | دالة |
| `فرق_شارينج_بروتوكول_تابل_فروم_جسون` | `delta_sharing.protocol.Table.from_json` | دالة |
| `فرق_شارينج_بروتوكول_ستشيما` | `delta_sharing.protocol.Schema` | دالة |
| `فرق_شارينج_بروتوكول_ستشيما_فروم_جسون` | `delta_sharing.protocol.Schema.from_json` | دالة |
| `فرق_شارينج_بروتوكول_شار` | `delta_sharing.protocol.Share` | دالة |
| `فرق_شارينج_بروتوكول_شار_فروم_جسون` | `delta_sharing.protocol.Share.from_json` | دالة |
| `فرق_شارينج_بروتوكول_فرق_شارينج_بروفيل` | `delta_sharing.protocol.DeltaSharingProfile` | دالة |
| `فرق_شارينج_بروتوكول_فرق_شارينج_بروفيل_اقرأ_فروم_ملف` | `delta_sharing.protocol.DeltaSharingProfile.read_from_file` | دالة |
| `فرق_شارينج_بروتوكول_فرق_شارينج_بروفيل_فروم_جسون` | `delta_sharing.protocol.DeltaSharingProfile.from_json` | دالة |
| `فرق_شارينج_بروتوكول_فورمات` | `delta_sharing.protocol.Format` | دالة |
| `فرق_شارينج_بروتوكول_فورمات_فروم_جسون` | `delta_sharing.protocol.Format.from_json` | دالة |
| `فرق_شارينج_بروتوكول_كدف_خيارات` | `delta_sharing.protocol.CdfOptions` | دالة |
| `فرق_شارينج_بروتوكول_ملف_اكتيون` | `delta_sharing.protocol.FileAction` | دالة |
| `فرق_شارينج_بروتوكول_ملف_اكتيون_جلب_تشانج_نوع_كول_قيمة` | `delta_sharing.protocol.FileAction.get_change_type_col_value` | دالة |
| `فرق_شارينج_بروتوكول_ملف_اكتيون_فروم_جسون` | `delta_sharing.protocol.FileAction.from_json` | دالة |
| `فرق_شارينج_بروتوكول_ميتاداتا` | `delta_sharing.protocol.Metadata` | دالة |
| `فرق_شارينج_بروتوكول_ميتاداتا_فروم_جسون` | `delta_sharing.protocol.Metadata.from_json` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير` | `delta_sharing.reader.DeltaSharingReader` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير_إلى_ارو` | `delta_sharing.reader.DeltaSharingReader.to_arrow` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير_إلى_بانداس` | `delta_sharing.reader.DeltaSharingReader.to_pandas` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير_إلى_ريكورد_باتش_ريدير` | `delta_sharing.reader.DeltaSharingReader.to_record_batch_reader` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير_إلى_ريكورد_باتشيس` | `delta_sharing.reader.DeltaSharingReader.to_record_batches` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير_تابل_تشانجيس_إلى_ارو` | `delta_sharing.reader.DeltaSharingReader.table_changes_to_arrow` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير_تابل_تشانجيس_إلى_بانداس` | `delta_sharing.reader.DeltaSharingReader.table_changes_to_pandas` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير_تابل_تشانجيس_إلى_ريكورد_باتش_ريدير` | `delta_sharing.reader.DeltaSharingReader.table_changes_to_record_batch_reader` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير_تابل_تشانجيس_إلى_ريكورد_باتشيس` | `delta_sharing.reader.DeltaSharingReader.table_changes_to_record_batches` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير_جسون_محمول_هينتس` | `delta_sharing.reader.DeltaSharingReader.jsonPredicateHints` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير_حد` | `delta_sharing.reader.DeltaSharingReader.limit` | دالة |
| `فرق_شارينج_ريدير_فرق_شارينج_ريدير_محمول_هينتس` | `delta_sharing.reader.DeltaSharingReader.predicateHints` | دالة |
| `فرق_شارينج_ريست_كلينت_إعادة_محاولة_ويث_أسّي_باكوف` | `delta_sharing.rest_client.retry_with_exponential_backoff` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت` | `delta_sharing.rest_client.DataSharingRestClient` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_أغلق` | `delta_sharing.rest_client.DataSharingRestClient.close` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_احذف_شارينج_كابابيليتيس_هيدير` | `delta_sharing.rest_client.DataSharingRestClient.remove_sharing_capabilities_header` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_احذف_فرق_فورمات_هيدير` | `delta_sharing.rest_client.DataSharingRestClient.remove_delta_format_header` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_اوتوريسولف_كويري_فورمات` | `delta_sharing.rest_client.DataSharingRestClient.autoresolve_query_format` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_ضبط_شارينج_كابابيليتيس_هيدير` | `delta_sharing.rest_client.DataSharingRestClient.set_sharing_capabilities_header` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_ضبط_فرق_فورمات_هيدير` | `delta_sharing.rest_client.DataSharingRestClient.set_delta_format_header` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_تابل_تشانجيس` | `delta_sharing.rest_client.DataSharingRestClient.list_table_changes` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_تابليس` | `delta_sharing.rest_client.DataSharingRestClient.list_tables` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_ستشيماس` | `delta_sharing.rest_client.DataSharingRestClient.list_schemas` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_شاريس` | `delta_sharing.rest_client.DataSharingRestClient.list_shares` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_فيليس_ين_تابل` | `delta_sharing.rest_client.DataSharingRestClient.list_files_in_table` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_قائمة_كل_تابليس` | `delta_sharing.rest_client.DataSharingRestClient.list_all_tables` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_كويري_تابل_فيرسيون` | `delta_sharing.rest_client.DataSharingRestClient.query_table_version` | دالة |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_كويري_تابل_ميتاداتا` | `delta_sharing.rest_client.DataSharingRestClient.query_table_metadata` | دالة |
| `فرق_شارينج_ريست_كلينت_قائمة_تابل_تشانجيس_ريسبونس` | `delta_sharing.rest_client.ListTableChangesResponse` | دالة |
| `فرق_شارينج_ريست_كلينت_قائمة_تابليس_ريسبونس` | `delta_sharing.rest_client.ListTablesResponse` | دالة |
| `فرق_شارينج_ريست_كلينت_قائمة_ستشيماس_ريسبونس` | `delta_sharing.rest_client.ListSchemasResponse` | دالة |
| `فرق_شارينج_ريست_كلينت_قائمة_شاريس_ريسبونس` | `delta_sharing.rest_client.ListSharesResponse` | دالة |
| `فرق_شارينج_ريست_كلينت_قائمة_فيليس_ين_تابل_ريسبونس` | `delta_sharing.rest_client.ListFilesInTableResponse` | دالة |
| `فرق_شارينج_ريست_كلينت_قائمة_كل_تابليس_ريسبونس` | `delta_sharing.rest_client.ListAllTablesResponse` | دالة |
| `فرق_شارينج_ريست_كلينت_كويري_تابل_فيرسيون_ريسبونس` | `delta_sharing.rest_client.QueryTableVersionResponse` | دالة |
| `فرق_شارينج_ريست_كلينت_كويري_تابل_ميتاداتا_ريسبونس` | `delta_sharing.rest_client.QueryTableMetadataResponse` | دالة |
| `فرق_شارينج_فاك_تشيكبوينت_جلب_فاك_تشيكبوينت_بيت_اري` | `delta_sharing.fake_checkpoint.get_fake_checkpoint_byte_array` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_تشانجيس` | `delta_sharing.delta_sharing.TableChanges` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_تشانجيس_إلى_ارو` | `delta_sharing.delta_sharing.TableChanges.to_arrow` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_تشانجيس_إلى_بانداس` | `delta_sharing.delta_sharing.TableChanges.to_pandas` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_تشانجيس_إلى_ريكورد_باتش_ريدير` | `delta_sharing.delta_sharing.TableChanges.to_record_batch_reader` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_تشانجيس_إلى_ريكورد_باتشيس` | `delta_sharing.delta_sharing.TableChanges.to_record_batches` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_تشانجيس_إلى_سبارك` | `delta_sharing.delta_sharing.TableChanges.to_spark` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_سنابشوت` | `delta_sharing.delta_sharing.TableSnapshot` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_سنابشوت_إلى_ارو` | `delta_sharing.delta_sharing.TableSnapshot.to_arrow` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_سنابشوت_إلى_بانداس` | `delta_sharing.delta_sharing.TableSnapshot.to_pandas` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_سنابشوت_إلى_ريكورد_باتش_ريدير` | `delta_sharing.delta_sharing.TableSnapshot.to_record_batch_reader` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_سنابشوت_إلى_ريكورد_باتشيس` | `delta_sharing.delta_sharing.TableSnapshot.to_record_batches` | دالة |
| `فرق_شارينج_فرق_شارينج_تابل_سنابشوت_إلى_سبارك` | `delta_sharing.delta_sharing.TableSnapshot.to_spark` | دالة |
| `فرق_شارينج_فرق_شارينج_جلب_تابل_بروتوكول` | `delta_sharing.delta_sharing.get_table_protocol` | دالة |
| `فرق_شارينج_فرق_شارينج_جلب_تابل_فيرسيون` | `delta_sharing.delta_sharing.get_table_version` | دالة |
| `فرق_شارينج_فرق_شارينج_جلب_تابل_ميتاداتا` | `delta_sharing.delta_sharing.get_table_metadata` | دالة |
| `فرق_شارينج_فرق_شارينج_حمّل_اس_ارو` | `delta_sharing.delta_sharing.load_as_arrow` | دالة |
| `فرق_شارينج_فرق_شارينج_حمّل_اس_بانداس` | `delta_sharing.delta_sharing.load_as_pandas` | دالة |
| `فرق_شارينج_فرق_شارينج_حمّل_اس_سبارك` | `delta_sharing.delta_sharing.load_as_spark` | دالة |
| `فرق_شارينج_فرق_شارينج_حمّل_تابل_تشانجيس_اس_ارو` | `delta_sharing.delta_sharing.load_table_changes_as_arrow` | دالة |
| `فرق_شارينج_فرق_شارينج_حمّل_تابل_تشانجيس_اس_بانداس` | `delta_sharing.delta_sharing.load_table_changes_as_pandas` | دالة |
| `فرق_شارينج_فرق_شارينج_حمّل_تابل_تشانجيس_اس_سبارك` | `delta_sharing.delta_sharing.load_table_changes_as_spark` | دالة |
| `فرق_شارينج_فرق_شارينج_شارينج_كلينت` | `delta_sharing.delta_sharing.SharingClient` | دالة |
| `فرق_شارينج_فرق_شارينج_شارينج_كلينت_تابل` | `delta_sharing.delta_sharing.SharingClient.table` | دالة |
| `فرق_شارينج_فرق_شارينج_شارينج_كلينت_قائمة_تابليس` | `delta_sharing.delta_sharing.SharingClient.list_tables` | دالة |
| `فرق_شارينج_فرق_شارينج_شارينج_كلينت_قائمة_ستشيماس` | `delta_sharing.delta_sharing.SharingClient.list_schemas` | دالة |
| `فرق_شارينج_فرق_شارينج_شارينج_كلينت_قائمة_شاريس` | `delta_sharing.delta_sharing.SharingClient.list_shares` | دالة |
| `فرق_شارينج_فرق_شارينج_شارينج_كلينت_قائمة_كل_تابليس` | `delta_sharing.delta_sharing.SharingClient.list_all_tables` | دالة |
| `فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل` | `delta_sharing.delta_sharing.DeltaSharingTable` | دالة |
| `فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_إلى_ارو` | `delta_sharing.delta_sharing.DeltaSharingTable.to_arrow` | دالة |
| `فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_إلى_بانداس` | `delta_sharing.delta_sharing.DeltaSharingTable.to_pandas` | دالة |
| `فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_إلى_ريكورد_باتش_ريدير` | `delta_sharing.delta_sharing.DeltaSharingTable.to_record_batch_reader` | دالة |
| `فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_إلى_ريكورد_باتشيس` | `delta_sharing.delta_sharing.DeltaSharingTable.to_record_batches` | دالة |
| `فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_إلى_سبارك` | `delta_sharing.delta_sharing.DeltaSharingTable.to_spark` | دالة |
| `فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_بروتوكول` | `delta_sharing.delta_sharing.DeltaSharingTable.protocol` | دالة |
| `فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_تشانجيس` | `delta_sharing.delta_sharing.DeltaSharingTable.changes` | دالة |
| `فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_سنابشوت` | `delta_sharing.delta_sharing.DeltaSharingTable.snapshot` | دالة |
| `فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_فيرسيون` | `delta_sharing.delta_sharing.DeltaSharingTable.version` | دالة |
| `فرق_شارينج_فرق_شارينج_فرق_شارينج_تابل_ميتاداتا` | `delta_sharing.delta_sharing.DeltaSharingTable.metadata` | دالة |
| `فرق_شارينج_كونفيرتير_إلى_ارو_ستشيما` | `delta_sharing.converter.to_arrow_schema` | دالة |
| `فرق_شارينج_كونفيرتير_إلى_ارو_نوع` | `delta_sharing.converter.to_arrow_type` | دالة |
| `فرق_شارينج_كونفيرتير_إلى_كونفيرتير` | `delta_sharing.converter.to_converter` | دالة |
| `فرق_شارينج_كونفيرتير_إلى_كونفيرتيرس` | `delta_sharing.converter.to_converters` | دالة |
| `فرق_شارينج_كونفيرتير_جلب_يمبتي_تابل` | `delta_sharing.converter.get_empty_table` | دالة |
| `فرق_شارينج_بروتوكول_بروتوكول_كورينت` | `delta_sharing.protocol.Protocol.CURRENT` | ثابت |
| `فرق_شارينج_بروتوكول_فرق_شارينج_بروفيل_كورينت` | `delta_sharing.protocol.DeltaSharingProfile.CURRENT` | ثابت |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_AND_باركويت_ريسبونس_فورمات` | `delta_sharing.rest_client.DataSharingRestClient.DELTA_AND_PARQUET_RESPONSE_FORMAT` | ثابت |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_CDF_ريدير_فيتوريس` | `delta_sharing.rest_client.DataSharingRestClient.DELTA_CDF_READER_FEATURES` | ثابت |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_TABLE_فيرسيون_هيدير` | `delta_sharing.rest_client.DataSharingRestClient.DELTA_TABLE_VERSION_HEADER` | ثابت |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_ريسبونس_فورمات` | `delta_sharing.rest_client.DataSharingRestClient.DELTA_RESPONSE_FORMAT` | ثابت |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_سنابشوت_ريدير_فيتوريس` | `delta_sharing.rest_client.DataSharingRestClient.DELTA_SNAPSHOT_READER_FEATURES` | ثابت |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_DELTA_فورمات` | `delta_sharing.rest_client.DataSharingRestClient.DELTA_FORMAT` | ثابت |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_USER_AGENT` | `delta_sharing.rest_client.DataSharingRestClient.USER_AGENT` | ثابت |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_باركويت_فورمات` | `delta_sharing.rest_client.DataSharingRestClient.PARQUET_FORMAT` | ثابت |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_فيرسيونليس_CDF` | `delta_sharing.rest_client.DataSharingRestClient.VERSIONLESS_CDF` | ثابت |
| `فرق_شارينج_ريست_كلينت_بيانات_شارينج_ريست_كلينت_كابابيليتيس_هيدير` | `delta_sharing.rest_client.DataSharingRestClient.CAPABILITIES_HEADER` | ثابت |
| `فرق_شارينج_فاك_تشيكبوينت_FAKE_تشيكبوينت_B64_ينكوديد` | `delta_sharing.fake_checkpoint.FAKE_CHECKPOINT_B64_ENCODED` | ثابت |
