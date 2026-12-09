# CreateAttachmentUploadSession400ResponseError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**message** | **str** |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_attachment_upload_session400_response_error import CreateAttachmentUploadSession400ResponseError

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAttachmentUploadSession400ResponseError from a JSON string
create_attachment_upload_session400_response_error_instance = CreateAttachmentUploadSession400ResponseError.from_json(json)
# print the JSON string representation of the object
print(CreateAttachmentUploadSession400ResponseError.to_json())

# convert the object into a dict
create_attachment_upload_session400_response_error_dict = create_attachment_upload_session400_response_error_instance.to_dict()
# create an instance of CreateAttachmentUploadSession400ResponseError from a dict
create_attachment_upload_session400_response_error_from_dict = CreateAttachmentUploadSession400ResponseError.from_dict(create_attachment_upload_session400_response_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


