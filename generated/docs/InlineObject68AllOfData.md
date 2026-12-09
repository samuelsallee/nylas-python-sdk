# InlineObject68AllOfData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action_items** | [**NotetakerMediaActionItems**](NotetakerMediaActionItems.md) |  | [optional] 
**recording** | [**NotetakerMediaRecording**](NotetakerMediaRecording.md) |  | [optional] 
**summary** | [**NotetakerMediaSummary**](NotetakerMediaSummary.md) |  | [optional] 
**thumbnail** | [**NotetakerMediaThumbnail**](NotetakerMediaThumbnail.md) |  | [optional] 
**transcript** | [**NotetakerMediaTranscript**](NotetakerMediaTranscript.md) |  | [optional] 
**errors** | [**List[InlineObject68AllOfDataAllOfErrorsInner]**](InlineObject68AllOfDataAllOfErrorsInner.md) | Enabled files that Nylas couldn&#39;t generate. Present only in &#x60;207&#x60; responses. | [optional] 

## Example

```python
from nylas_python_sdk.models.inline_object68_all_of_data import InlineObject68AllOfData

# TODO update the JSON string below
json = "{}"
# create an instance of InlineObject68AllOfData from a JSON string
inline_object68_all_of_data_instance = InlineObject68AllOfData.from_json(json)
# print the JSON string representation of the object
print(InlineObject68AllOfData.to_json())

# convert the object into a dict
inline_object68_all_of_data_dict = inline_object68_all_of_data_instance.to_dict()
# create an instance of InlineObject68AllOfData from a dict
inline_object68_all_of_data_from_dict = InlineObject68AllOfData.from_dict(inline_object68_all_of_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


