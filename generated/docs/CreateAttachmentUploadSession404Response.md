# CreateAttachmentUploadSession404Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** |  | [optional] 
**error** | [**CreateAttachmentUploadSession404ResponseError**](CreateAttachmentUploadSession404ResponseError.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_attachment_upload_session404_response import CreateAttachmentUploadSession404Response

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAttachmentUploadSession404Response from a JSON string
create_attachment_upload_session404_response_instance = CreateAttachmentUploadSession404Response.from_json(json)
# print the JSON string representation of the object
print(CreateAttachmentUploadSession404Response.to_json())

# convert the object into a dict
create_attachment_upload_session404_response_dict = create_attachment_upload_session404_response_instance.to_dict()
# create an instance of CreateAttachmentUploadSession404Response from a dict
create_attachment_upload_session404_response_from_dict = CreateAttachmentUploadSession404Response.from_dict(create_attachment_upload_session404_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


