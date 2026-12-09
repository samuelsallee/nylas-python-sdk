# NotetakerMedia

The media files for a Notetaker. Each file is present only if Nylas generated it. The recording, transcript, summary, and action items also require the matching Notetaker setting.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action_items** | [**NotetakerMediaActionItems**](NotetakerMediaActionItems.md) |  | [optional] 
**recording** | [**NotetakerMediaRecording**](NotetakerMediaRecording.md) |  | [optional] 
**summary** | [**NotetakerMediaSummary**](NotetakerMediaSummary.md) |  | [optional] 
**thumbnail** | [**NotetakerMediaThumbnail**](NotetakerMediaThumbnail.md) |  | [optional] 
**transcript** | [**NotetakerMediaTranscript**](NotetakerMediaTranscript.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.notetaker_media import NotetakerMedia

# TODO update the JSON string below
json = "{}"
# create an instance of NotetakerMedia from a JSON string
notetaker_media_instance = NotetakerMedia.from_json(json)
# print the JSON string representation of the object
print(NotetakerMedia.to_json())

# convert the object into a dict
notetaker_media_dict = notetaker_media_instance.to_dict()
# create an instance of NotetakerMedia from a dict
notetaker_media_from_dict = NotetakerMedia.from_dict(notetaker_media_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


