# CreateAttachmentUploadSession500ResponseError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**message** | **str** |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_attachment_upload_session500_response_error import CreateAttachmentUploadSession500ResponseError

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAttachmentUploadSession500ResponseError from a JSON string
create_attachment_upload_session500_response_error_instance = CreateAttachmentUploadSession500ResponseError.from_json(json)
# print the JSON string representation of the object
print(CreateAttachmentUploadSession500ResponseError.to_json())

# convert the object into a dict
create_attachment_upload_session500_response_error_dict = create_attachment_upload_session500_response_error_instance.to_dict()
# create an instance of CreateAttachmentUploadSession500ResponseError from a dict
create_attachment_upload_session500_response_error_from_dict = CreateAttachmentUploadSession500ResponseError.from_dict(create_attachment_upload_session500_response_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


