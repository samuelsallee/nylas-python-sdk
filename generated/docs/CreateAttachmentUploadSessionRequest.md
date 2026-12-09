# CreateAttachmentUploadSessionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filename** | **str** | The name of the file as it will appear in the email. No allowlist or sanitization is applied. | 
**content_type** | **str** | The MIME type of the file (for example, &#x60;application/pdf&#x60;, &#x60;image/png&#x60;). No MIME allowlist is applied — any non-empty string is accepted and passed through to storage. | 
**size** | **int** | Expected file size in bytes. Recommended — when provided, Nylas validates that the uploaded object matches this size at completion. If omitted, the size-match check is skipped and any non-zero upload is accepted. Maximum: &#x60;157286400&#x60; (150 MB). | [optional] 

## Example

```python
from nylas_python_sdk.models.create_attachment_upload_session_request import CreateAttachmentUploadSessionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAttachmentUploadSessionRequest from a JSON string
create_attachment_upload_session_request_instance = CreateAttachmentUploadSessionRequest.from_json(json)
# print the JSON string representation of the object
print(CreateAttachmentUploadSessionRequest.to_json())

# convert the object into a dict
create_attachment_upload_session_request_dict = create_attachment_upload_session_request_instance.to_dict()
# create an instance of CreateAttachmentUploadSessionRequest from a dict
create_attachment_upload_session_request_from_dict = CreateAttachmentUploadSessionRequest.from_dict(create_attachment_upload_session_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


