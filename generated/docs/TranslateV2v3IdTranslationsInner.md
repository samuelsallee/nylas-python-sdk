# TranslateV2v3IdTranslationsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**v2_resource_id** | **str** | The v2 Nylas ID. | [optional] 
**v3_resource_id** | **str** | The v3 Provider ID. | [optional] 

## Example

```python
from nylas_python_sdk.models.translate_v2v3_id_translations_inner import TranslateV2v3IdTranslationsInner

# TODO update the JSON string below
json = "{}"
# create an instance of TranslateV2v3IdTranslationsInner from a JSON string
translate_v2v3_id_translations_inner_instance = TranslateV2v3IdTranslationsInner.from_json(json)
# print the JSON string representation of the object
print(TranslateV2v3IdTranslationsInner.to_json())

# convert the object into a dict
translate_v2v3_id_translations_inner_dict = translate_v2v3_id_translations_inner_instance.to_dict()
# create an instance of TranslateV2v3IdTranslationsInner from a dict
translate_v2v3_id_translations_inner_from_dict = TranslateV2v3IdTranslationsInner.from_dict(translate_v2v3_id_translations_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


