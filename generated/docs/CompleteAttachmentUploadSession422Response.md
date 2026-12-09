# CompleteAttachmentUploadSession422Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** |  | [optional] 
**error** | [**CompleteAttachmentUploadSession422ResponseError**](CompleteAttachmentUploadSession422ResponseError.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.complete_attachment_upload_session422_response import CompleteAttachmentUploadSession422Response

# TODO update the JSON string below
json = "{}"
# create an instance of CompleteAttachmentUploadSession422Response from a JSON string
complete_attachment_upload_session422_response_instance = CompleteAttachmentUploadSession422Response.from_json(json)
# print the JSON string representation of the object
print(CompleteAttachmentUploadSession422Response.to_json())

# convert the object into a dict
complete_attachment_upload_session422_response_dict = complete_attachment_upload_session422_response_instance.to_dict()
# create an instance of CompleteAttachmentUploadSession422Response from a dict
complete_attachment_upload_session422_response_from_dict = CompleteAttachmentUploadSession422Response.from_dict(complete_attachment_upload_session422_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


