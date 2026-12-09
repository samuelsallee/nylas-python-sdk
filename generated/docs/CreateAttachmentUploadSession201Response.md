# CreateAttachmentUploadSession201Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**CreateAttachmentUploadSession201ResponseData**](CreateAttachmentUploadSession201ResponseData.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_attachment_upload_session201_response import CreateAttachmentUploadSession201Response

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAttachmentUploadSession201Response from a JSON string
create_attachment_upload_session201_response_instance = CreateAttachmentUploadSession201Response.from_json(json)
# print the JSON string representation of the object
print(CreateAttachmentUploadSession201Response.to_json())

# convert the object into a dict
create_attachment_upload_session201_response_dict = create_attachment_upload_session201_response_instance.to_dict()
# create an instance of CreateAttachmentUploadSession201Response from a dict
create_attachment_upload_session201_response_from_dict = CreateAttachmentUploadSession201Response.from_dict(create_attachment_upload_session201_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


