# CreateAttachmentUploadSession401Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** |  | [optional] 
**error** | [**CreateAttachmentUploadSession401ResponseError**](CreateAttachmentUploadSession401ResponseError.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_attachment_upload_session401_response import CreateAttachmentUploadSession401Response

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAttachmentUploadSession401Response from a JSON string
create_attachment_upload_session401_response_instance = CreateAttachmentUploadSession401Response.from_json(json)
# print the JSON string representation of the object
print(CreateAttachmentUploadSession401Response.to_json())

# convert the object into a dict
create_attachment_upload_session401_response_dict = create_attachment_upload_session401_response_instance.to_dict()
# create an instance of CreateAttachmentUploadSession401Response from a dict
create_attachment_upload_session401_response_from_dict = CreateAttachmentUploadSession401Response.from_dict(create_attachment_upload_session401_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


