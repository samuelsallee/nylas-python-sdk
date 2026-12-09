# AutoConferencingAutocreate

When you include `autocreate` in your request, Nylas automatically creates the conference for the event and appends the conferencing details to the event description.  If the `provider` is `Zoom Meeting`, your Zoom OAuth app must include the following [granular scopes](https://developers.zoom.us/docs/integrations/oauth-scopes-granular/) for Nylas to manage meetings on behalf of the user:  - `meeting:write:meeting` — required to **create** Zoom meetings. - `meeting:update:meeting` — required to **update** Zoom meetings (for example, when event time or title changes). - `meeting:delete:meeting` — required to **delete** Zoom meetings (when events are removed).  If any of these scopes are missing, the Zoom API rejects the request. After adding scopes to your Zoom app, affected users must re-authenticate their grant so their access tokens include the new scopes.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conf_grant_id** | **str** | The grant ID of the account that hosts the conference. The user that belongs to this grant acts as the conference host: they join the conference at the scheduled time and admit other participants during the meeting.  Include &#x60;conf_grant_id&#x60; when the conferencing &#x60;provider&#x60; isn&#39;t available on the user&#39;s own account — for example, when the &#x60;provider&#x60; is &#x60;Google Meet&#x60; but the user authenticated with a Microsoft account (cross-provider autocreation). When the &#x60;provider&#x60; is &#x60;Zoom Meeting&#x60;, &#x60;conf_grant_id&#x60; is always required. | [optional] 
**conf_settings** | **Dict[str, object]** | Optional provider-specific settings that Nylas passes through when it creates the conference. For &#x60;Zoom Meeting&#x60;, each key is sent as a top-level parameter to [Zoom&#39;s Create a Meeting API](https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/#operation/meetingCreate) — for example, &#x60;agenda&#x60;, &#x60;password&#x60;, or Zoom&#39;s own &#x60;settings&#x60; object. Nylas does _not_ validate these values. They can make your Zoom integration more accessible but potentially less secure, so review your organization&#39;s security requirements. | [optional] 

## Example

```python
from nylas_python_sdk.models.auto_conferencing_autocreate import AutoConferencingAutocreate

# TODO update the JSON string below
json = "{}"
# create an instance of AutoConferencingAutocreate from a JSON string
auto_conferencing_autocreate_instance = AutoConferencingAutocreate.from_json(json)
# print the JSON string representation of the object
print(AutoConferencingAutocreate.to_json())

# convert the object into a dict
auto_conferencing_autocreate_dict = auto_conferencing_autocreate_instance.to_dict()
# create an instance of AutoConferencingAutocreate from a dict
auto_conferencing_autocreate_from_dict = AutoConferencingAutocreate.from_dict(auto_conferencing_autocreate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


