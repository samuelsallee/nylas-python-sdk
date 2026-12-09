# PostSessionsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**configuration_id** | **str** | The ID of the Scheduler Configuration object for the session. You must include either &#x60;configuration_id&#x60; or &#x60;slug&#x60;, but not both. The Configuration must have &#x60;requires_session_auth&#x60; set to &#x60;true&#x60;. | [optional] 
**slug** | **str** | The slug of the Scheduler Configuration object for the session. You can use &#x60;slug&#x60; instead of &#x60;configuration_id&#x60;. You must include either &#x60;configuration_id&#x60; or &#x60;slug&#x60;, but not both. | [optional] 
**time_to_live** | **int** | The time to live for the session in minutes. The maximum value is &#x60;30&#x60;. | [optional] [default to 5]

## Example

```python
from nylas_python_sdk.models.post_sessions_request import PostSessionsRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PostSessionsRequest from a JSON string
post_sessions_request_instance = PostSessionsRequest.from_json(json)
# print the JSON string representation of the object
print(PostSessionsRequest.to_json())

# convert the object into a dict
post_sessions_request_dict = post_sessions_request_instance.to_dict()
# create an instance of PostSessionsRequest from a dict
post_sessions_request_from_dict = PostSessionsRequest.from_dict(post_sessions_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


