# TranslateV2idToProviderIdRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**resource_type** | **str** | The resourece(s) to get translations for. | 
**v2_account_id** | **str** | The v2 connected account ID to get translations for. | 
**nylas_ids** | **List[str]** | (Optional) The list of v2 IDs to translate. If omitted, Nylas returns up to 3000 IDs for the requested resource types related to that v2 connected account. Results are returned sorted by creation date, ascending. | [optional] 
**start_from_timestamp** | **int** | (Optional) The Unix timestamp to search for results created after that timestamp. | [optional] 
**next_page_number** | **int** | (Optional) The page number for the next set of results. This appears in the response only if there are more results available. | [optional] 

## Example

```python
from nylas_python_sdk.models.translate_v2id_to_provider_id_request import TranslateV2idToProviderIdRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TranslateV2idToProviderIdRequest from a JSON string
translate_v2id_to_provider_id_request_instance = TranslateV2idToProviderIdRequest.from_json(json)
# print the JSON string representation of the object
print(TranslateV2idToProviderIdRequest.to_json())

# convert the object into a dict
translate_v2id_to_provider_id_request_dict = translate_v2id_to_provider_id_request_instance.to_dict()
# create an instance of TranslateV2idToProviderIdRequest from a dict
translate_v2id_to_provider_id_request_from_dict = TranslateV2idToProviderIdRequest.from_dict(translate_v2id_to_provider_id_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


