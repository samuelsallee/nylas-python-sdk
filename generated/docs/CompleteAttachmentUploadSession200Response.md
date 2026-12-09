# CompleteAttachmentUploadSession200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** |  | [optional] 
**data** | [**CompleteAttachmentUploadSession200ResponseData**](CompleteAttachmentUploadSession200ResponseData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.complete_attachment_upload_session200_response import CompleteAttachmentUploadSession200Response

# TODO update the JSON string below
json = "{}"
# create an instance of CompleteAttachmentUploadSession200Response from a JSON string
complete_attachment_upload_session200_response_instance = CompleteAttachmentUploadSession200Response.from_json(json)
# print the JSON string representation of the object
print(CompleteAttachmentUploadSession200Response.to_json())

# convert the object into a dict
complete_attachment_upload_session200_response_dict = complete_attachment_upload_session200_response_instance.to_dict()
# create an instance of CompleteAttachmentUploadSession200Response from a dict
complete_attachment_upload_session200_response_from_dict = CompleteAttachmentUploadSession200Response.from_dict(complete_attachment_upload_session200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


