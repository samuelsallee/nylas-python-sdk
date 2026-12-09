# DomainObject


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Globally unique identifier for the domain. | [optional] 
**name** | **str** | A human-readable label for the domain. | [optional] 
**branded** | **bool** | If &#x60;true&#x60;, the domain is a Nylas-provided &#x60;nylas.email&#x60; subdomain. | [optional] 
**domain_address** | **str** | The domain address (for example, &#x60;mail.example.com&#x60;). | [optional] 
**organization_id** | **str** | The ID of the Nylas organization that owns the domain. | [optional] 
**region** | **str** | The Nylas data center region where the domain is registered. | [optional] 
**verified_ownership** | **bool** | If &#x60;true&#x60;, the domain&#39;s ownership TXT record is verified. | [optional] 
**verified_dkim** | **bool** | If &#x60;true&#x60;, the domain&#39;s DKIM TXT record is verified. | [optional] 
**verified_spf** | **bool** | If &#x60;true&#x60;, the domain&#39;s SPF record is verified. | [optional] 
**verified_mx** | **bool** | If &#x60;true&#x60;, the domain&#39;s MX record is verified. | [optional] 
**verified_feedback** | **bool** | If &#x60;true&#x60;, the domain&#39;s feedback MX record is verified. | [optional] 
**verified_dmarc** | **bool** | This is &#x60;true&#x60; for Nylas-provided &#x60;nylas.email&#x60; domains (&#x60;branded&#x60; is &#x60;true&#x60;) and &#x60;false&#x60; for custom domains, because Nylas doesn&#39;t check DMARC on custom domains. Publish a DMARC record for your custom domain to improve deliverability. | [optional] 
**verified_arc** | **bool** | This is &#x60;true&#x60; for Nylas-provided &#x60;nylas.email&#x60; domains (&#x60;branded&#x60; is &#x60;true&#x60;) and &#x60;false&#x60; for custom domains, because Nylas doesn&#39;t check ARC on custom domains. | [optional] 
**disabled** | **bool** | If &#x60;true&#x60;, Nylas has disabled the domain and you can&#39;t change it. Contact Nylas Support. | [optional] 
**dkim_public_key** | **str** | The public key in the domain&#39;s DKIM record. | [optional] 
**dkim_submitted_at** | **float** | When Nylas last submitted the domain&#39;s DKIM key for signing, as a Unix timestamp in seconds. | [optional] 
**created_at** | **float** | When the domain was created, as a Unix timestamp in seconds. | [optional] 
**updated_at** | **float** | When the domain was last updated, as a Unix timestamp in seconds. | [optional] 

## Example

```python
from nylas_python_sdk.models.domain_object import DomainObject

# TODO update the JSON string below
json = "{}"
# create an instance of DomainObject from a JSON string
domain_object_instance = DomainObject.from_json(json)
# print the JSON string representation of the object
print(DomainObject.to_json())

# convert the object into a dict
domain_object_dict = domain_object_instance.to_dict()
# create an instance of DomainObject from a dict
domain_object_from_dict = DomainObject.from_dict(domain_object_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


