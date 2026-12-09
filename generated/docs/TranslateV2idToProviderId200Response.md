# TranslateV2idToProviderId200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**TranslateV2v3Id**](TranslateV2v3Id.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.translate_v2id_to_provider_id200_response import TranslateV2idToProviderId200Response

# TODO update the JSON string below
json = "{}"
# create an instance of TranslateV2idToProviderId200Response from a JSON string
translate_v2id_to_provider_id200_response_instance = TranslateV2idToProviderId200Response.from_json(json)
# print the JSON string representation of the object
print(TranslateV2idToProviderId200Response.to_json())

# convert the object into a dict
translate_v2id_to_provider_id200_response_dict = translate_v2id_to_provider_id200_response_instance.to_dict()
# create an instance of TranslateV2idToProviderId200Response from a dict
translate_v2id_to_provider_id200_response_from_dict = TranslateV2idToProviderId200Response.from_dict(translate_v2id_to_provider_id200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


