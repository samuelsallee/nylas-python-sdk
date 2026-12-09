# CreateNotetakerConfigRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_id** | **str** | Optional. If provided, must match the application ID associated with your API key — Nylas infers the application from your credentials when this field is omitted. | [optional] 
**workspace_id** | **str** | The workspace ID. Provide to create a workspace-scope configuration. Mutually exclusive with &#x60;grant_id&#x60;. | [optional] 
**grant_id** | **str** | The grant ID. Provide to create a policy-only grant configuration for [dispatch suppression](/docs/v3/notetaker/dispatch-suppression/). Grant configurations support only &#x60;dispatch_disabled_until&#x60; — requests that include &#x60;notetaker_settings&#x60; or &#x60;deduplication_policy&#x60; return &#x60;400 Bad Request&#x60;. The configuration&#39;s &#x60;config_id&#x60; is the grant ID. Mutually exclusive with &#x60;workspace_id&#x60;. A request that includes &#x60;grant_id&#x60; and is authenticated with an application API key returns &#x60;404 Not Found&#x60;. | [optional] 
**display_name** | **str** | A human-readable name to identify this configuration. | [optional] 
**notetaker_settings** | [**NotetakerSettings**](NotetakerSettings.md) | The settings for this configuration. Required for application and workspace configurations; it can be an empty object. Grant configurations don&#39;t accept this field. | [optional] 
**deduplication_policy** | **str** | Controls deduplication for an application or workspace configuration. Grant configurations do not accept this field. | [optional] 
**dispatch_disabled_until** | **datetime** | An RFC 3339 timestamp that suppresses Notetaker dispatch while it&#39;s in the future. Accepted on application, workspace, and grant configurations. While active, Nylas rejects immediate join requests and doesn&#39;t dispatch scheduled Notetakers governed by this configuration. See [Pause Notetaker dispatch](/docs/v3/notetaker/dispatch-suppression/). | [optional] 

## Example

```python
from nylas_python_sdk.models.create_notetaker_config_request import CreateNotetakerConfigRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateNotetakerConfigRequest from a JSON string
create_notetaker_config_request_instance = CreateNotetakerConfigRequest.from_json(json)
# print the JSON string representation of the object
print(CreateNotetakerConfigRequest.to_json())

# convert the object into a dict
create_notetaker_config_request_dict = create_notetaker_config_request_instance.to_dict()
# create an instance of CreateNotetakerConfigRequest from a dict
create_notetaker_config_request_from_dict = CreateNotetakerConfigRequest.from_dict(create_notetaker_config_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


