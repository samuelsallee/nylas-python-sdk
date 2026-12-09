# CompleteAttachmentUploadSession200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attachment_id** | **str** | The attachment ID. Pass this value as &#x60;{ \&quot;id\&quot;: \&quot;&lt;attachment_id&gt;\&quot; }&#x60; in the &#x60;attachments&#x60; array of a send or draft request. | [optional] 
**grant_id** | **str** |  | [optional] 
**status** | **str** | Upload session status. Always &#x60;ready&#x60; on success. | [optional] 

## Example

```python
from nylas_python_sdk.models.complete_attachment_upload_session200_response_data import CompleteAttachmentUploadSession200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of CompleteAttachmentUploadSession200ResponseData from a JSON string
complete_attachment_upload_session200_response_data_instance = CompleteAttachmentUploadSession200ResponseData.from_json(json)
# print the JSON string representation of the object
print(CompleteAttachmentUploadSession200ResponseData.to_json())

# convert the object into a dict
complete_attachment_upload_session200_response_data_dict = complete_attachment_upload_session200_response_data_instance.to_dict()
# create an instance of CompleteAttachmentUploadSession200ResponseData from a dict
complete_attachment_upload_session200_response_data_from_dict = CompleteAttachmentUploadSession200ResponseData.from_dict(complete_attachment_upload_session200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


