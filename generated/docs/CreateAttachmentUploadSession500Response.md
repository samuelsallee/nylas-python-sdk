# CreateAttachmentUploadSession500Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** |  | [optional] 
**error** | [**CreateAttachmentUploadSession500ResponseError**](CreateAttachmentUploadSession500ResponseError.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_attachment_upload_session500_response import CreateAttachmentUploadSession500Response

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAttachmentUploadSession500Response from a JSON string
create_attachment_upload_session500_response_instance = CreateAttachmentUploadSession500Response.from_json(json)
# print the JSON string representation of the object
print(CreateAttachmentUploadSession500Response.to_json())

# convert the object into a dict
create_attachment_upload_session500_response_dict = create_attachment_upload_session500_response_instance.to_dict()
# create an instance of CreateAttachmentUploadSession500Response from a dict
create_attachment_upload_session500_response_from_dict = CreateAttachmentUploadSession500Response.from_dict(create_attachment_upload_session500_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


