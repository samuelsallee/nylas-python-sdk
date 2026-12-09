# VideoOutput

A static image the Notetaker bot shows as its camera feed when it joins a meeting, instead of a blank tile. Sometimes called the bot avatar. Supported on Google Meet, Microsoft Teams, and Zoom; on other providers the bot joins without showing the image. Author images at a 16:9 aspect ratio. Text in the image appears mirrored in the recording.  Upload the image in one of two ways:  - **Multipart** (recommended): send the request as `multipart/form-data` and set   `file_key` to the name of the file part that contains the image. The JSON part must be   named `config` on the configuration endpoints and `notetaker` on the Notetaker   endpoints. File parts up to 4 MiB. - **JSON + base64**: send `media_type` and `data` together on a plain `application/json`   request. The decoded image must be 1,376,256 bytes (about 1.31 MB) or smaller.  Accepted formats are PNG, JPEG, and static WebP, up to 3840x2160 pixels and no more than 8,294,400 total pixels. The format is detected from the file content, not the declared content type.  On `PATCH`, omitting `video_output` preserves the existing image, sending a new image replaces it, and sending an empty object (`{}`) disables video output at that layer.  Accepted when you create or update a configuration or a Notetaker. Not supported on calendar sync or event sync requests. See [Notetaker custom video output](/docs/v3/notetaker/custom-video-output/).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_key** | **str** | The name of the multipart file part that contains the image. Only valid on &#x60;multipart/form-data&#x60; requests, must reference exactly one file part, and cannot be combined with &#x60;media_type&#x60; or &#x60;data&#x60;. | [optional] 
**media_type** | **str** | The image MIME type. On a JSON write, required together with &#x60;data&#x60; and must match the actual file content. Always returned in responses. | [optional] 
**data** | **bytes** | The base64-encoded image bytes. Only valid on &#x60;application/json&#x60; requests, required together with &#x60;media_type&#x60;, and must decode to 1,376,256 bytes or smaller. | [optional] 
**size** | **int** | The stored image size in bytes. Read-only; rejected on writes. | [optional] [readonly] 
**preview_url** | **str** | A signed URL for previewing the stored image. Valid for 1 hour; fetch the configuration again to get a fresh URL. Read-only; rejected on writes. | [optional] [readonly] 
**preview_url_expires_at** | **int** | When &#x60;preview_url&#x60; expires, as a Unix timestamp in seconds. Read-only; rejected on writes. | [optional] [readonly] 

## Example

```python
from nylas_python_sdk.models.video_output import VideoOutput

# TODO update the JSON string below
json = "{}"
# create an instance of VideoOutput from a JSON string
video_output_instance = VideoOutput.from_json(json)
# print the JSON string representation of the object
print(VideoOutput.to_json())

# convert the object into a dict
video_output_dict = video_output_instance.to_dict()
# create an instance of VideoOutput from a dict
video_output_from_dict = VideoOutput.from_dict(video_output_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


