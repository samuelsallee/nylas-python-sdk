# NotetakerMediaSummary

Details about the meeting summary.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **float** | When the file was created, in seconds using the Unix timestamp format. | [optional] 
**expires_at** | **float** | When the file will be deleted from the Nylas servers, in seconds using the Unix timestamp format. | [optional] 
**name** | **str** | The file name. | [optional] 
**size** | **int** | The size of the file, in bytes. | [optional] 
**ttl** | **float** | Seconds remaining until the file is deleted from Nylas servers. This is the difference between &#x60;expires_at&#x60; and the time when you made your request. Download URLs expire separately, 60 minutes after they&#39;re generated. | [optional] 
**type** | **str** | The file type. | [optional] 
**url** | **str** | A link to the summary. | [optional] 

## Example

```python
from nylas_python_sdk.models.notetaker_media_summary import NotetakerMediaSummary

# TODO update the JSON string below
json = "{}"
# create an instance of NotetakerMediaSummary from a JSON string
notetaker_media_summary_instance = NotetakerMediaSummary.from_json(json)
# print the JSON string representation of the object
print(NotetakerMediaSummary.to_json())

# convert the object into a dict
notetaker_media_summary_dict = notetaker_media_summary_instance.to_dict()
# create an instance of NotetakerMediaSummary from a dict
notetaker_media_summary_from_dict = NotetakerMediaSummary.from_dict(notetaker_media_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


