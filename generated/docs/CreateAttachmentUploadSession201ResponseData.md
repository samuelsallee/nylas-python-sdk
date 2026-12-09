# CreateAttachmentUploadSession201ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attachment_id** | **str** | Unique identifier for the upload session (UUID v4). Use this value when completing the session and when referencing the attachment in a send or draft. | [optional] 
**method** | **str** | The HTTP method to use when uploading the file to &#x60;url&#x60;. Always &#x60;PUT&#x60;. | [optional] 
**url** | **str** | Google Cloud Storage resumable upload URL. &#x60;PUT&#x60; the file bytes directly here — no Nylas authorization header is required, because this is a GCS-signed URL. | [optional] 
**headers** | **Dict[str, str]** | Headers to include when uploading to &#x60;url&#x60;. | [optional] 
**expires_at** | **datetime** | When the upload session expires (RFC 3339). One hour from creation by default. | [optional] 
**max_size** | **int** | Maximum allowed file size in bytes. | [optional] 
**size** | **int** | Expected file size in bytes, echoing the request. &#x60;0&#x60; if &#x60;size&#x60; was not provided on session creation. | [optional] 
**content_type** | **str** | MIME type of the file. | [optional] 
**filename** | **str** | Name of the file. | [optional] 
**grant_id** | **str** | The grant ID the upload session belongs to. | [optional] 

## Example

```python
from nylas_python_sdk.models.create_attachment_upload_session201_response_data import CreateAttachmentUploadSession201ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAttachmentUploadSession201ResponseData from a JSON string
create_attachment_upload_session201_response_data_instance = CreateAttachmentUploadSession201ResponseData.from_json(json)
# print the JSON string representation of the object
print(CreateAttachmentUploadSession201ResponseData.to_json())

# convert the object into a dict
create_attachment_upload_session201_response_data_dict = create_attachment_upload_session201_response_data_instance.to_dict()
# create an instance of CreateAttachmentUploadSession201ResponseData from a dict
create_attachment_upload_session201_response_data_from_dict = CreateAttachmentUploadSession201ResponseData.from_dict(create_attachment_upload_session201_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


