# TranslateV2v3Id


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**v2_application_id** | **str** | The ID of the v2 Nylas application the connected account belongs to. | 
**v2_account_id** | **str** | The ID of v2 connected account you are requesting translations for. | 
**resource_type** | **str** | The names of the v2 resources you&#39;re requesting translations for.  To request Gmail&#39;s \&quot;labels\&quot;, include &#x60;folders&#x60;. (Nylas v3 consolidates folders and labels into one resource.) | 
**translations** | [**List[TranslateV2v3IdTranslationsInner]**](TranslateV2v3IdTranslationsInner.md) | A list of v2 Nylas IDs and their v3 Provider ID counterparts, according to the requested resource type and v2 connected account. | 
**next_page_number** | **int** | A page number for next set of results, if more results are available. This field does not appear if there are no more results. | [optional] 

## Example

```python
from nylas_python_sdk.models.translate_v2v3_id import TranslateV2v3Id

# TODO update the JSON string below
json = "{}"
# create an instance of TranslateV2v3Id from a JSON string
translate_v2v3_id_instance = TranslateV2v3Id.from_json(json)
# print the JSON string representation of the object
print(TranslateV2v3Id.to_json())

# convert the object into a dict
translate_v2v3_id_dict = translate_v2v3_id_instance.to_dict()
# create an instance of TranslateV2v3Id from a dict
translate_v2v3_id_from_dict = TranslateV2v3Id.from_dict(translate_v2v3_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


