# DraftsTrackingOptions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**opens** | **bool** |  | [optional] 
**thread_replies** | **bool** |  | [optional] 
**links** | **bool** |  | [optional] 
**label** | **str** |  | [optional] 
**domain_name** | **str** | The custom hostname to use for link click and message open tracking. The hostname must be registered to the authenticated organization in the [Nylas Dashboard](https://dashboard.nylas.com/organization/domains?tab&#x3D;hosted-auth) and have an active certificate.  Custom tracking hostnames are available on select plans. Contact your Nylas account representative or the [Nylas Sales team](https://www.nylas.com/contact-sales/) to enable this feature for your organization.  Nylas trims surrounding whitespace, removes one trailing dot, and converts ASCII letters to lowercase before looking up the hostname. Provide an ASCII fully qualified hostname without a URL scheme, path, port, or wildcard.  You must enable &#x60;links&#x60;, &#x60;opens&#x60;, or both when you provide this field. A custom tracking hostname does not support &#x60;thread_replies&#x60; by itself. If you omit this field, Nylas uses its regional tracking hostname. Invalid, inactive, blocked, deleted, and unowned hostnames return the same generic &#x60;400&#x60; response. If Nylas cannot complete the explicit ownership and certificate lookup, it returns a &#x60;5xx&#x60; response without falling back to a Nylas hostname. | [optional] 

## Example

```python
from nylas_python_sdk.models.drafts_tracking_options import DraftsTrackingOptions

# TODO update the JSON string below
json = "{}"
# create an instance of DraftsTrackingOptions from a JSON string
drafts_tracking_options_instance = DraftsTrackingOptions.from_json(json)
# print the JSON string representation of the object
print(DraftsTrackingOptions.to_json())

# convert the object into a dict
drafts_tracking_options_dict = drafts_tracking_options_instance.to_dict()
# create an instance of DraftsTrackingOptions from a dict
drafts_tracking_options_from_dict = DraftsTrackingOptions.from_dict(drafts_tracking_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


