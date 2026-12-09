# CreateAttachmentUploadSession400Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** |  | [optional] 
**error** | [**CreateAttachmentUploadSession400ResponseError**](CreateAttachmentUploadSession400ResponseError.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_attachment_upload_session400_response import CreateAttachmentUploadSession400Response

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAttachmentUploadSession400Response from a JSON string
create_attachment_upload_session400_response_instance = CreateAttachmentUploadSession400Response.from_json(json)
# print the JSON string representation of the object
print(CreateAttachmentUploadSession400Response.to_json())

# convert the object into a dict
create_attachment_upload_session400_response_dict = create_attachment_upload_session400_response_instance.to_dict()
# create an instance of CreateAttachmentUploadSession400Response from a dict
create_attachment_upload_session400_response_from_dict = CreateAttachmentUploadSession400Response.from_dict(create_attachment_upload_session400_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


