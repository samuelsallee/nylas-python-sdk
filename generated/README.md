# nylas-python-sdk
The Nylas API is designed using the [REST](https://en.wikipedia.org/wiki/Representational_State_Transfer) ideology to provide simple and predictable URIs to access and modify objects. Requests support [standard HTTP methods](https://www.w3.org/Protocols/rfc2616/rfc2616-sec9.html) like `GET`, `PUT`, `POST`, and `DELETE`, and [standard status codes](https://www.w3.org/Protocols/rfc2616/rfc2616-sec10.html). Response bodies are always UTF-8 encoded JSON objects, unless explicitly documented otherwise.

You can use the [Nylas Postman collection](https://www.postman.com/trynylas/workspace/nylas-api/overview) to quickly start using the Nylas APIs. For more information, check out the [Nylas Postman collection documentation](/docs/v3/api-references/postman/).

[<img src=\"https://run.pstmn.io/button.svg\" alt=\"Run In Postman\" style=\"width: 128px; height: 32px;\">](https://god.gw.postman.com/run-collection/21157315-b864762a-ddbb-4e08-bcc5-e87bb51a825a?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D21157315-b864762a-ddbb-4e08-bcc5-e87bb51a825a%26entityType%3Dcollection%26workspaceId%3De36cf1fc-a749-494d-9c8c-f3c28f18c342#?env%5Bv3%20Environment%5D=W3sia2V5IjoiYmFzZVVybCIsInZhbHVlIjoiaHR0cHM6Ly9hcGkudXMubnlsYXMuY29tIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik55bGFzIEFQSSBiYXNlIFVSTC4gVXNlIGh0dHBzOi8vYXBpLmV1Lm55bGFzLmNvbSBmb3IgdGhlIEVVIHJlZ2lvbi4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImJlYXJlclRva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJZb3VyIE55bGFzIEFQSSBrZXkgZnJvbSB0aGUgRGFzaGJvYXJkIChodHRwczovL2Rhc2hib2FyZC5ueWxhcy5jb20pLiBVc2VkIGZvciBhbGwgYXV0aGVudGljYXRlZCByZXF1ZXN0cy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImdyYW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiVGhlIGdyYW50IElEIHJlcHJlc2VudGluZyBhbiBlbmQgdXNlcidzIGNvbm5lY3RlZCBhY2NvdW50LiBSZXF1aXJlZCBmb3IgRUNDICYgU2NoZWR1bGVyIGNvbGxlY3Rpb25zLiBGaW5kIHRoaXMgaW4gdGhlIERhc2hib2FyZCB1bmRlciBHcmFudHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhY2Nlc3NfdG9rZW4iLCJ2YWx1ZSI6IiIsInR5cGUiOiJzZWNyZXQiLCJkZXNjcmlwdGlvbiI6IkEgdXNlci1sZXZlbCBhY2Nlc3MgdG9rZW4gcmV0dXJuZWQgZnJvbSB0aGUgT0F1dGggZmxvdy4gQWx0ZXJuYXRpdmUgdG8gdXNpbmcgQVBJIGtleSArIGdyYW50X2lkIGZvciBwZXItdXNlciBhdXRoLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBwbGljYXRpb25faWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJZb3VyIE55bGFzIGFwcGxpY2F0aW9uIElELiBBdXRvLXNldCBieSB0aGUgJ1ZlcmlmeSBBUEkga2V5JyByZXF1ZXN0IGluIHRoZSBBZG1pbiBjb2xsZWN0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoicHJvdmlkZXIiLCJ2YWx1ZSI6Imdvb2dsZSIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJBdXRoIHByb3ZpZGVyIGZvciBjb25uZWN0b3Igb3BlcmF0aW9uczogZ29vZ2xlLCBtaWNyb3NvZnQsIGltYXAsIG9yIHZpcnR1YWwtY2FsZW5kYXIuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJjYWxsYmFja19pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlJlZGlyZWN0IFVSSSBJRC4gU2V0IGFmdGVyIGNyZWF0aW5nIGEgY2FsbGJhY2sgVVJJIGluIHRoZSBBZG1pbiBjb2xsZWN0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY3JlZGVudGlhbF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkNvbm5lY3RvciBjcmVkZW50aWFsIElEIGZvciBzZXJ2aWNlIGFjY291bnRzIG9yIGFwcCBwYXNzd29yZHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3ZWJob29rX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiV2ViaG9vayBkZXN0aW5hdGlvbiBJRC4gU2V0IGFmdGVyIGNyZWF0aW5nIGEgd2ViaG9vay4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNoYW5uZWxfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJQdWIvU3ViIGNoYW5uZWwgSUQuIFNldCBhZnRlciBjcmVhdGluZyBhIGNoYW5uZWwuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3b3Jrc3BhY2VfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJXb3Jrc3BhY2UgSUQgZm9yIGdyYW50IGdyb3VwaW5nICYgb3JnYW5pemF0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBpX2tleV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkFQSSBrZXkgcmVzb3VyY2UgSUQgKG5vdCB0aGUga2V5IGl0c2VsZikuIFVzZWQgZm9yIG1hbmFnaW5nIEFQSSBrZXlzIHZpYSB0aGUgQWRtaW4gQVBJLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibnlsYXNfY2xpZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiWW91ciBOeWxhcyBhcHBsaWNhdGlvbidzIGNsaWVudCBJRC4gVXNlZCBpbiBob3N0ZWQgT0F1dGggYXV0aG9yaXphdGlvbiBVUkxzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibnlsYXNfY2xpZW50X3NlY3JldCIsInZhbHVlIjoiIiwidHlwZSI6InNlY3JldCIsImRlc2NyaXB0aW9uIjoiWW91ciBOeWxhcyBhcHBsaWNhdGlvbidzIGNsaWVudCBzZWNyZXQuIFVzZWQgaW4gdGhlIE9BdXRoIHRva2VuIGV4Y2hhbmdlIHN0ZXAuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJyZWRpcmVjdF91cmkiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJPQXV0aCBjYWxsYmFjayBVUkwgcmVnaXN0ZXJlZCB3aXRoIHlvdXIgTnlsYXMgYXBwbGljYXRpb24uIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJyZXNwb25zZV90eXBlIiwidmFsdWUiOiJjb2RlIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik9BdXRoIHJlc3BvbnNlIHR5cGUuIFVzZSAnY29kZScgZm9yIHNlcnZlci1zaWRlIGF1dGggKHJlY29tbWVuZGVkKSBvciAndG9rZW4nIGZvciBjbGllbnQtc2lkZS4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNvZGUiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJBdXRob3JpemF0aW9uIGNvZGUgcmV0dXJuZWQgZnJvbSBob3N0ZWQgT0F1dGguIFVzZWQgdG8gZXhjaGFuZ2UgZm9yIGFuIGFjY2VzcyB0b2tlbi4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImlkX3Rva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiSUQgdG9rZW4gZm9yIGN1c3RvbSBhdXRoZW50aWNhdGlvbiBmbG93cy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImVtYWlsIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRW1haWwgYWRkcmVzcyB1c2VkIGFzIGxvZ2luX2hpbnQgaW4gT0F1dGggZmxvd3MuIFByZS1maWxscyB0aGUgcHJvdmlkZXIgc2lnbi1pbiBwYWdlLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZ29vZ2xlX2NsaWVudF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IllvdXIgR29vZ2xlIE9BdXRoIGNsaWVudCBJRC4gVXNlZCB3aGVuIGNyZWF0aW5nIGEgR29vZ2xlIGNvbm5lY3Rvci4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6Imdvb2dsZV9jbGllbnRfc2VjcmV0IiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJZb3VyIEdvb2dsZSBPQXV0aCBjbGllbnQgc2VjcmV0LiBVc2VkIHdoZW4gY3JlYXRpbmcgYSBHb29nbGUgY29ubmVjdG9yLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY2FsZW5kYXJfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJDYWxlbmRhciBJRC4gQ2FuIGJlIHRoZSBncmFudCdzIGVtYWlsIGFkZHJlc3Mgb3IgJ3ByaW1hcnknIGZvciB0aGUgZGVmYXVsdCBjYWxlbmRhci4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImV2ZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRXZlbnQgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGNyZWF0aW5nIG9yIGxpc3RpbmcgZXZlbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibWVzc2FnZV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik1lc3NhZ2UgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGxpc3Rpbmcgb3Igc2VuZGluZyBtZXNzYWdlcy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InRocmVhZF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlRocmVhZCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gbGlzdGluZyB0aHJlYWRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZHJhZnRfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJEcmFmdCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgZHJhZnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZm9sZGVyX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRm9sZGVyIG9yIGxhYmVsIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBsaXN0aW5nIGZvbGRlcnMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhdHRhY2htZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiQXR0YWNobWVudCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gbGlzdGluZyBtZXNzYWdlIGF0dGFjaG1lbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY29udGFjdF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkNvbnRhY3QgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGxpc3Rpbmcgb3IgY3JlYXRpbmcgY29udGFjdHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJub3RldGFrZXJfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJOb3RldGFrZXIgSUQuIFNldCBhZnRlciBpbnZpdGluZyBhIG5vdGV0YWtlciBib3QgdG8gYSBtZWV0aW5nLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoidGVtcGxhdGVfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJNZXNzYWdlIHRlbXBsYXRlIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyB0ZW1wbGF0ZXMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3b3JrZmxvd19pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IldvcmtmbG93IElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyB3b3JrZmxvd3MuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJzY2hlZHVsZV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNjaGVkdWxlIElEIGZvciBFeHRyYWN0QUkgb3BlcmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImRvbWFpbl9uYW1lIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRG9tYWluIG5hbWUgZm9yIGN1c3RvbSBkb21haW4gb3BlcmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNvbmZpZ3VyYXRpb25faWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJTY2hlZHVsZXIgY29uZmlndXJhdGlvbiBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgYSBjb25maWd1cmF0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5Ijoic2Vzc2lvbl9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNjaGVkdWxlciBzZXNzaW9uIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyBhIHNlc3Npb24uIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJib29raW5nX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiQm9va2luZyBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgYSBib29raW5nLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZ3JvdXBfZXZlbnRfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJHcm91cCBldmVudCBJRCBmb3IgY29sbGFib3JhdGl2ZSBzY2hlZHVsaW5nIHdpdGggbXVsdGlwbGUgcGFydGljaXBhbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5Ijoic2NoZWR1bGVyU2Vzc2lvblRva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJTaG9ydC1saXZlZCBzZXNzaW9uIHRva2VuIGZvciBwdWJsaWMtZmFjaW5nIFNjaGVkdWxlciBlbmRwb2ludHMgKEF2YWlsYWJpbGl0eSwgQm9va2luZ3MpLiBDcmVhdGVkIHZpYSB0aGUgU2Vzc2lvbnMgZW5kcG9pbnQuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ2Ml9zY2hlZHVsZXJfc2x1ZyIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNsdWcgZnJvbSBhIHYyIFNjaGVkdWxlciBwYWdlLiBVc2VkIGZvciBtaWdyYXRpbmcgdjIgc2NoZWR1bGluZyBwYWdlcyB0byB2MyBjb25maWd1cmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InBhZ2VfdG9rZW4iLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJQYWdpbmF0aW9uIGN1cnNvci4gUGFzcyB0aGUgbmV4dF9jdXJzb3IgdmFsdWUgZnJvbSBhIGxpc3QgcmVzcG9uc2UgdG8gZ2V0IHRoZSBuZXh0IHBhZ2Ugb2YgcmVzdWx0cy4iLCJlbmFibGVkIjp0cnVlfV0=)

## Enable compression to optimize performance

The Email, Calendar, Contacts, and Scheduler APIs return gzip-compressed responses when your request includes the [`Accept-Encoding: gzip`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Accept-Encoding) header. Most HTTP libraries negotiate and decompress gzip responses automatically. With curl, use `--compressed`. Nylas skips compression for responses under about 200 bytes.

Compression pairs well with [query parameters](#query-parameters) that limit the number of objects returned and [field selection](#reduce-response-size-with-field-selection) that limits which fields come back in each object. For the full walkthrough, including webhook, Pub/Sub, and SNS compression, see [Reducing payload size with compression](/docs/dev-guide/best-practices/compression/).

## Query parameters

Nylas allows you to include query parameters in `GET` requests that return a list of results. Query parameters let you narrow the results Nylas returns, meaning fewer requests to the provider and less data for your application to sift through. For more information, see [Rate limits in Nylas](/docs/dev-guide/platform/rate-limits/).

The table below shows the query parameters you can use for the `GET` requests in the Email, Calendar, Contacts, and Notetaker APIs.

| Endpoint                                                                                          | Query parameters                                                                                                                                                                                                                                                                               |
| :------------------------------------------------------------------------------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [`GET /v3/grants/<NYLAS_GRANT_ID>/calendars`](/docs/reference/api/calendar/get-all-calendars/)    | `limit`, `page_token`, `metadata_pair`, `select`                                                                                                                                                                                                                                               |
| [`GET /v3/grants/<NYLAS_GRANT_ID>/events`](/docs/reference/api/events/get-all-events/)            | `calendar_id` (required), `limit`, `page_token`, `show_cancelled`, `title`, `description`, `ical_uid`, `location`, `start`, `end`, `master_event_id`, `metadata_pair`, `busy`, `updated_before`, `updated_after`, `attendees`, `event_type`, `expand_recurring`, `tentative_as_busy`, `select` |
| [`GET /v3/grants/<NYLAS_GRANT_ID>/drafts`](/docs/reference/api/drafts/get-drafts/)                | `limit`, `page_token`, `subject`, `any_email`, `to`, `cc`, `bcc`, `starred`, `thread_id`, `has_attachment`, `query_imap`, `select`                                                                                                                                                             |
| [`GET /v3/grants/<NYLAS_GRANT_ID>/messages`](/docs/reference/api/messages/get-messages/)          | `limit`, `page_token`, `subject`, `any_email`, `to`, `from`, `cc`, `bcc`, `in`, `unread`, `starred`, `thread_id`, `received_before`, `received_after`, `has_attachment`, `fields`, `search_query_native`, `metadata_pair`, `query_imap`, `shared_from`, `select`                               |
| [`GET /v3/grants/<NYLAS_GRANT_ID>/threads`](/docs/reference/api/threads/get-threads/)             | `limit`, `page_token`, `subject`, `any_email`, `to`, `from`, `cc`, `bcc`, `in`, `unread`, `starred`, `latest_message_before`, `latest_message_after`, `has_attachment`, `search_query_native`, `earliest_message_date`, `shared_folder_id`, `shared_from`, `select`                            |
| [`GET /v3/grants/<NYLAS_GRANT_ID>/folders`](/docs/reference/api/folders/get-folder/)              | `limit`, `page_token`, `parent_id`, `include_hidden_folders`, `shared_from`, `single_level`, `select`                                                                                                                                                                                          |
| [`GET /v3/grants/<NYLAS_GRANT_ID>/contacts`](/docs/reference/api/contacts/list-contact/)          | `limit`, `page_token`, `email`, `phone_number`, `source`, `group`, `recurse`, `metadata_pair`, `select`                                                                                                                                                                                        |
| [`GET /v3/grants/<NYLAS_GRANT_ID>/notetakers`](/docs/reference/api/notetaker/get-all-notetakers/) | `limit`, `page_token`, `prev_page_token`, `join_time_start`, `join_time_end`, `state`, `order_by`, `order_direction`                                                                                                                                                                           |

You can use the `limit` parameter to set the maximum number of results Nylas returns for your request. Nylas recommends setting a lower `limit` if you encounter rate limits on the provider. For more information, see [Avoiding rate limits in Nylas](/docs/dev-guide/best-practices/rate-limits/).

Nylas supports case-insensitive partial matches for some query parameters:

- `description`, `location`, and `title` in [Get all Events requests](/docs/reference/api/events/get-all-events/).
- `subject` in [Get all Messages](/docs/reference/api/messages/get-messages/), [Get all Drafts](/docs/reference/api/drafts/get-drafts/), and [Get all Threads](/docs/reference/api/threads/get-threads/) requests.

If the specified field contains the query term, Nylas matches it regardless of the case. For example, if you set the `subject` query parameter to `march` in a Get all Messages request, Nylas might return the following messages:

- \"Company **March** Meeting\"
- \"Today in history: Mussolini's **march** on Rome\"
- \"Your coupon code: **mARch**\"

Since Nylas matches keywords, it won't return the following messages:

- \"Confirmation code: abc**March**123\"
- \"**M**cDonald's golden **arch**es\"

## Pagination

Nylas might return multiple pages of data when you make a \"Get all\" request (for example, [Get all Events](/docs/reference/api/events/get-all-events/)). When this happens, Nylas includes the `next_cursor` field in its response. You can pass the value of `next_cursor` as the `page_token` query parameter in your next request to get the next page of results.

You can use the `limit` parameter to specify the maximum number of results you want in one page of data. If you see rate limits from the provider, try using a smaller `limit` value.

| Query Parameter | Type    | Description                                                                                                                       |
| :-------------- | :------ | :-------------------------------------------------------------------------------------------------------------------------------- |
| `limit`         | integer | The number of objects to return, up to a maximum of `200` (defaults to `50`).                                                     |
| `page_token`    | string  | An identifier that specifies which page of data to return. This value should be taken from the `next_cursor` response body field. |

## Updating objects

`PUT` and `PATCH` requests behave similarly in Nylas: when you make a request, Nylas replaces all data in the nested object with the information you define. Because of this, your request might fail if you don't include all mandatory fields.

Nylas doesn't erase the data from fields that you don't include in your request, so you can define only the mandatory fields and any that you want to update.

## Grant ID patterns

Nylas supports multiple patterns for identifying grants in API calls. This flexibility allows you to reference grants using the identifier that's most convenient for your application, whether that's the Nylas grant ID, the user's email address, an external ID from your system, or a special shorthand syntax.

All endpoint paths that include `{grant_id}` support these patterns. For example, you can use any of these patterns with endpoints like `/v3/grants/{grant_id}/messages`, `/v3/grants/{grant_id}/events`, `/v3/grants/{grant_id}/contacts`, and others.

| Pattern                  | Description                                                                                                                                                                                                             | Authorization           |
| :----------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------- |
| `<grant_id>`             | The Nylas grant ID (for example, `GET /v3/grants/e19f8e1a-eb1c-4673-b602-ba4a189b18bd/messages`). This is the standard format.                                                                                          | API key or access token |
| `grant:<grant_id>`       | Explicitly prefixed Nylas grant ID (for example, `GET /v3/grants/grant:e19f8e1a-eb1c-4673-b602-ba4a189b18bd/messages`). This format is useful for clarity when working with multiple identifier types.                  | API key or access token |
| `<email_address>`        | The email address associated with the grant (for example, `GET /v3/grants/user@example.com/messages`). Nylas looks up the grant associated with this email address.                                                     | API key or access token |
| `email:<email_address>`  | Explicitly prefixed email address (for example, `GET /v3/grants/email:user@example.com/messages`). This format is useful for clarity when the email address might be ambiguous.                                         | API key or access token |
| `external:<external_id>` | An external ID from your system (for example, `GET /v3/grants/external:user-12345/messages`). This allows you to reference grants using your own identifiers. For more information, see the External IDs documentation. | API key or access token |
| `me`                     | A special shorthand syntax (for example, `GET /v3/grants/me/messages`). Nylas looks up the grant associated with the request's access token.                                                                            | Access token only       |

The `me` syntax is particularly useful for client-side applications where you authenticate end users with access tokens. You can't use this syntax with API key authorization, because there is no grant associated with an API key.

## Metadata

You can use the `metadata` object to add key-value pairs to Calendar, Event, Message, Draft, and Contact objects so you can store custom data with them. Contact Groups don't support metadata. Keys and values must be strings, and metadata can't be nested. If you want to filter on metadata, you must write values to one of the five [Nylas-specific keys](#metadata-keys-and-filtering).

For more information, see the [Metadata documentation](/docs/dev-guide/metadata/).

### Metadata keys and filtering

Nylas reserves five metadata keys (`key1`, `key2`, `key3`, `key4`, `key5`) and indexes their contents. In availability requests, Nylas uses `key5` to identify events that count towards the round-robin calculation. Scheduler sets `key5` to the Configuration ID on the events it books. For more information, see [Group availability and booking best practices](/docs/v3/calendar/group-booking/#round-robin-max-fairness-groups).

You can add values to each of these reserved keys, and filter by them with the `metadata_pair` query parameter, as in the following examples:

- `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/calendars?metadata_pair=key1:on-site`
- `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/events?calendar_id=<CALENDAR_ID>&metadata_pair=key1:on-site`
- `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/contacts?metadata_pair=key1:customer-123`

You can't combine `metadata_pair` with provider filters. For example, `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/calendars?metadata_pair=key1:plan-party&title=Birthday` returns an error. Event and Calendar queries accept `calendar_id`, `start`, `end`, and pagination parameters alongside `metadata_pair`. When you filter Messages or Drafts with `metadata_pair`, you can combine it only with `limit`, `page_token`, `select`, and `fields`. All other query parameters, including date filters like `received_before` and `received_after`, count as provider filters, and Nylas returns an error.

Results filtered by `metadata_pair` aren't returned in date order. Nylas pages through them oldest-tagged first, in the order metadata was first added to each object, so recently tagged objects appear on the last pages. To find them, follow `next_cursor` until the last page. The order of objects within a single page isn't guaranteed.

For Contacts, you can't combine `metadata_pair` with `email`, `phone_number`, `group`, `recurse`, or a non-default `source`. Pagination with `limit` and `page_token` is supported. Metadata is owned by Nylas and is never written to the provider's contact or vCard. Omitting `metadata` from an update preserves it, sending an object replaces it, and sending `{}` clears it.

## Reduce response size with field selection

Field selection allows you to use the `select` query parameter to specify which fields you want Nylas to include in the response.

You can use field selection for all Nylas API endpoints, _except_ the following:

- All `DELETE` endpoints.
- All Attachments endpoints.
- All Smart Compose endpoints.
- The Send Message endpoint.
- The Create a Draft endpoint.

Field selection helps to reduce the size of the response, improves latency, and helps you avoid rate limiting issues. You can also use it in cases where you want to avoid working with information from your users that you think might be sensitive.

Field selection can evaluate top-level object fields only. You cannot use it to return only nested fields.

<div id=\"admonition-info\">📝 <b>Note</b>: Nylas strongly suggests you always use field selection, so you only get the data that you need.</div>

For example, the following request specifies Nylas should return only the `id` and `name` fields of the Calendar object.

```bash
curl --request GET \\
  --url 'https://api.us.nylas.com/v3/grants/me/calendars?select=id,name'
```

The response payload includes only the `id` and `name` fields in the `data` object, as in the example below.

```json
{
  \"request_id\": \"5fa64c92-e840-4357-86b9-2aa364d35b88\",
  \"data\": [
    {
      \"id\": \"5d3qmne77v32r8l4phyuksl2x\",
      \"name\": \"My Calendar\"
    },
    {
      \"id\": \"5d3qmne77v32r23aphyuksl2x\",
      \"name\": \"My Calendar 2\"
    }
  ]
}
```

## Nylas encoding

Response bodies are always UTF-8 encoded JSON objects, unless explicitly documented otherwise.


This Python package is automatically generated by the [OpenAPI Generator](https://openapi-generator.tech) project:

- API version: v3
- Package version: 0.1.0
- Generator version: 7.28.0
- Build package: org.openapitools.codegen.languages.PythonClientCodegen
For more information, please visit [https://www.nylas.com/](https://www.nylas.com/)

## Requirements.

Python 3.11+

Packaging uses standard `[project]` metadata and `[dependency-groups]` (PEP 621/735).
Install the package with `python -m pip install .`; install development dependencies
with Poetry 2.2 or newer using `poetry install`, or pip 25.1 or newer using
`python -m pip install --group dev`. The latter installs the group, not the package.

## Installation & Usage
### pip install

If the python package is hosted on a repository, you can install directly using:

```sh
pip install git+https://github.com/GIT_USER_ID/GIT_REPO_ID.git
```
(you may need to run `pip` with root permission: `sudo pip install git+https://github.com/GIT_USER_ID/GIT_REPO_ID.git`)

Then import the package:
```python
import nylas_python_sdk
```

### Setuptools

Install via [Setuptools](http://pypi.python.org/pypi/setuptools).

```sh
python setup.py install --user
```
(or `sudo python setup.py install` to install the package for all users)

Then import the package:
```python
import nylas_python_sdk
```

### Tests

Execute `pytest` to run the tests.

## Getting Started

Please follow the [installation procedure](#installation--usage) and then run the following:

```python

import nylas_python_sdk
from nylas_python_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.us.nylas.com
# See configuration.py for a list of all supported configuration parameters.
configuration = nylas_python_sdk.Configuration(
    host = "https://api.us.nylas.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (NYLAS_API_KEY): NYLAS_API_KEY
configuration = nylas_python_sdk.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)


# Enter a context with an instance of the API client
async with nylas_python_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = nylas_python_sdk.AmazonSNSNotificationsApi(api_client)
    amazon_sns_input_payload = nylas_python_sdk.AmazonSnsInputPayload() # AmazonSnsInputPayload | Amazon SNS channel definition

    try:
        # Create an Amazon SNS channel
        api_response = await api_instance.create_sns_channel(amazon_sns_input_payload)
        print("The response of AmazonSNSNotificationsApi->create_sns_channel:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling AmazonSNSNotificationsApi->create_sns_channel: %s\n" % e)

```

## Documentation for API Endpoints

All URIs are relative to *https://api.us.nylas.com*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*AmazonSNSNotificationsApi* | [**create_sns_channel**](docs/AmazonSNSNotificationsApi.md#create_sns_channel) | **POST** /v3/channels/sns | Create an Amazon SNS channel
*AmazonSNSNotificationsApi* | [**delete_sns_by_id**](docs/AmazonSNSNotificationsApi.md#delete_sns_by_id) | **DELETE** /v3/channels/sns/{id} | Delete a specific Amazon SNS channel
*AmazonSNSNotificationsApi* | [**get_sns_by_id**](docs/AmazonSNSNotificationsApi.md#get_sns_by_id) | **GET** /v3/channels/sns/{id} | Get a specific Amazon SNS channel
*AmazonSNSNotificationsApi* | [**get_sns_channels**](docs/AmazonSNSNotificationsApi.md#get_sns_channels) | **GET** /v3/channels/sns | Get Amazon SNS channels for an application
*AmazonSNSNotificationsApi* | [**put_sns_by_id**](docs/AmazonSNSNotificationsApi.md#put_sns_by_id) | **PUT** /v3/channels/sns/{id} | Update an Amazon SNS channel
*AppMigrationApi* | [**migration_clone_single_account**](docs/AppMigrationApi.md#migration_clone_single_account) | **POST** /v3/migration-tools/grants/{account_id}/clone | Migrate v2 account to v3 grant
*AppMigrationApi* | [**migration_get_jobs**](docs/AppMigrationApi.md#migration_get_jobs) | **GET** /v3/migration-tools/jobs | Get migration jobs
*AppMigrationApi* | [**migration_import_v2_app**](docs/AppMigrationApi.md#migration_import_v2_app) | **POST** /v3/migration-tools/import-v2-app | Import v2 app settings to linked v3 app
*AppMigrationApi* | [**migration_link_v2v3_apps**](docs/AppMigrationApi.md#migration_link_v2v3_apps) | **POST** /v3/migration-tools/link-v2v3-apps | Link a v2 app to a v3 app
*AppMigrationApi* | [**migration_snapshot_batch_clone**](docs/AppMigrationApi.md#migration_snapshot_batch_clone) | **POST** /v3/migration-tools/snapshot-batch-clone | Batch clone v2 accounts to v3 grants
*ApplicationLevelTemplatesApi* | [**create_app_level_template**](docs/ApplicationLevelTemplatesApi.md#create_app_level_template) | **POST** /v3/templates | Create a template
*ApplicationLevelTemplatesApi* | [**delete_app_level_template**](docs/ApplicationLevelTemplatesApi.md#delete_app_level_template) | **DELETE** /v3/templates/{template_id} | Delete a template
*ApplicationLevelTemplatesApi* | [**get_app_level_template**](docs/ApplicationLevelTemplatesApi.md#get_app_level_template) | **GET** /v3/templates/{template_id} | Return a template
*ApplicationLevelTemplatesApi* | [**list_app_level_templates**](docs/ApplicationLevelTemplatesApi.md#list_app_level_templates) | **GET** /v3/templates | Return all templates
*ApplicationLevelTemplatesApi* | [**render_app_level_template**](docs/ApplicationLevelTemplatesApi.md#render_app_level_template) | **POST** /v3/templates/{template_id}/render | Render a template
*ApplicationLevelTemplatesApi* | [**render_template_html**](docs/ApplicationLevelTemplatesApi.md#render_template_html) | **POST** /v3/templates/render | Render template as HTML
*ApplicationLevelTemplatesApi* | [**update_app_level_template**](docs/ApplicationLevelTemplatesApi.md#update_app_level_template) | **PUT** /v3/templates/{template_id} | Update a template
*ApplicationLevelWorkflowsApi* | [**create_workflow**](docs/ApplicationLevelWorkflowsApi.md#create_workflow) | **POST** /v3/workflows | Create a workflow
*ApplicationLevelWorkflowsApi* | [**delete_workflow**](docs/ApplicationLevelWorkflowsApi.md#delete_workflow) | **DELETE** /v3/workflows/{workflow_id} | Delete a workflow
*ApplicationLevelWorkflowsApi* | [**get_workflow**](docs/ApplicationLevelWorkflowsApi.md#get_workflow) | **GET** /v3/workflows/{workflow_id} | Return a workflow
*ApplicationLevelWorkflowsApi* | [**list_workflows**](docs/ApplicationLevelWorkflowsApi.md#list_workflows) | **GET** /v3/workflows | Return all workflows
*ApplicationLevelWorkflowsApi* | [**update_workflow**](docs/ApplicationLevelWorkflowsApi.md#update_workflow) | **PUT** /v3/workflows/{workflow_id} | Update a workflow
*ApplicationsApi* | [**add_callback_uri**](docs/ApplicationsApi.md#add_callback_uri) | **POST** /v3/applications/redirect-uris | Add callback URI to application
*ApplicationsApi* | [**delete_callback_uri**](docs/ApplicationsApi.md#delete_callback_uri) | **DELETE** /v3/applications/redirect-uris/{id} | Delete a callback URI
*ApplicationsApi* | [**get_all_callback_uris**](docs/ApplicationsApi.md#get_all_callback_uris) | **GET** /v3/applications/redirect-uris | Get an application&#39;s callback URIs
*ApplicationsApi* | [**get_application**](docs/ApplicationsApi.md#get_application) | **GET** /v3/applications | Get application
*ApplicationsApi* | [**get_application_callback_uri**](docs/ApplicationsApi.md#get_application_callback_uri) | **GET** /v3/applications/redirect-uris/{id} | Return a callback URI
*ApplicationsApi* | [**update_application**](docs/ApplicationsApi.md#update_application) | **PATCH** /v3/applications | Update an application
*ApplicationsApi* | [**update_callback_uri**](docs/ApplicationsApi.md#update_callback_uri) | **PATCH** /v3/applications/redirect-uris/{id} | Update a callback URI
*AttachmentsApi* | [**complete_attachment_upload_session**](docs/AttachmentsApi.md#complete_attachment_upload_session) | **POST** /v3/grants/{grant_id}/attachment-uploads/{attachment_id}/complete | Complete an attachment upload session
*AttachmentsApi* | [**create_attachment_upload_session**](docs/AttachmentsApi.md#create_attachment_upload_session) | **POST** /v3/grants/{grant_id}/attachment-uploads | Create an attachment upload session
*AttachmentsApi* | [**get_attachments_id**](docs/AttachmentsApi.md#get_attachments_id) | **GET** /v3/grants/{grant_id}/attachments/{attachment_id} | Return Attachment metadata
*AttachmentsApi* | [**get_attachments_id_download**](docs/AttachmentsApi.md#get_attachments_id_download) | **GET** /v3/grants/{grant_id}/attachments/{attachment_id}/download | Download an Attachment
*AuthenticationAPIsApi* | [**byo_auth**](docs/AuthenticationAPIsApi.md#byo_auth) | **POST** /v3/connect/custom | Bring Your Own Authentication
*AuthenticationAPIsApi* | [**exchange_oauth2_token**](docs/AuthenticationAPIsApi.md#exchange_oauth2_token) | **POST** /v3/connect/token | Hosted OAuth - Token exchange
*AuthenticationAPIsApi* | [**get_oauth2_flow**](docs/AuthenticationAPIsApi.md#get_oauth2_flow) | **GET** /v3/connect/auth | Hosted OAuth - Authorization Request
*AuthenticationAPIsApi* | [**info_oauth2_token**](docs/AuthenticationAPIsApi.md#info_oauth2_token) | **GET** /v3/connect/tokeninfo | OAuth Token Info
*AuthenticationAPIsApi* | [**revoke_oauth2_token_and_grant**](docs/AuthenticationAPIsApi.md#revoke_oauth2_token_and_grant) | **POST** /v3/connect/revoke | Hosted OAuth - Revoke OAuth token
*AvailabilityApi* | [**get_availability**](docs/AvailabilityApi.md#get_availability) | **GET** /v3/scheduling/availability | Get availability
*BookingsApi* | [**delete_bookings_id**](docs/BookingsApi.md#delete_bookings_id) | **DELETE** /v3/scheduling/bookings/{booking_id} | Delete a booking
*BookingsApi* | [**get_bookings_id**](docs/BookingsApi.md#get_bookings_id) | **GET** /v3/scheduling/bookings/{booking_id} | Return a booking
*BookingsApi* | [**patch_bookings_id**](docs/BookingsApi.md#patch_bookings_id) | **PATCH** /v3/scheduling/bookings/{booking_id} | Reschedule a booking
*BookingsApi* | [**post_bookings**](docs/BookingsApi.md#post_bookings) | **POST** /v3/scheduling/bookings | Book an event
*BookingsApi* | [**put_bookings_id**](docs/BookingsApi.md#put_bookings_id) | **PUT** /v3/scheduling/bookings/{booking_id} | Confirm a booking
*CalendarApi* | [**create_calendar**](docs/CalendarApi.md#create_calendar) | **POST** /v3/grants/{grant_id}/calendars | Create a calendar
*CalendarApi* | [**delete_calendars_id**](docs/CalendarApi.md#delete_calendars_id) | **DELETE** /v3/grants/{grant_id}/calendars/{calendar_id} | Delete a calendar
*CalendarApi* | [**get_all_calendars**](docs/CalendarApi.md#get_all_calendars) | **GET** /v3/grants/{grant_id}/calendars | Return all calendars
*CalendarApi* | [**get_calendars_id**](docs/CalendarApi.md#get_calendars_id) | **GET** /v3/grants/{grant_id}/calendars/{calendar_id} | Return a calendar
*CalendarApi* | [**post_availability**](docs/CalendarApi.md#post_availability) | **POST** /v3/calendars/availability | Get availability
*CalendarApi* | [**post_calendars_free_busy**](docs/CalendarApi.md#post_calendars_free_busy) | **POST** /v3/grants/{grant_id}/calendars/free-busy | Get free/busy schedule
*CalendarApi* | [**put_calendars_id**](docs/CalendarApi.md#put_calendars_id) | **PUT** /v3/grants/{grant_id}/calendars/{calendar_id} | Update a calendar
*ConfigurationsApi* | [**delete_configurations_id**](docs/ConfigurationsApi.md#delete_configurations_id) | **DELETE** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id} | Delete a Configuration
*ConfigurationsApi* | [**get_configurations**](docs/ConfigurationsApi.md#get_configurations) | **GET** /v3/grants/{grant_id}/scheduling/configurations | Return all Configuration objects
*ConfigurationsApi* | [**get_configurations_id**](docs/ConfigurationsApi.md#get_configurations_id) | **GET** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id} | Return a Configuration
*ConfigurationsApi* | [**post_configurations**](docs/ConfigurationsApi.md#post_configurations) | **POST** /v3/grants/{grant_id}/scheduling/configurations | Create Configuration
*ConfigurationsApi* | [**put_configurations_id**](docs/ConfigurationsApi.md#put_configurations_id) | **PUT** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id} | Update Configuration
*ConnectorCredentialsApi* | [**create_credential**](docs/ConnectorCredentialsApi.md#create_credential) | **POST** /v3/connectors/{provider}/creds | Create a credential
*ConnectorCredentialsApi* | [**delete_credential_by_id**](docs/ConnectorCredentialsApi.md#delete_credential_by_id) | **DELETE** /v3/connectors/{provider}/creds/{id} | Delete credential
*ConnectorCredentialsApi* | [**get_credential_all**](docs/ConnectorCredentialsApi.md#get_credential_all) | **GET** /v3/connectors/{provider}/creds | List credentials
*ConnectorCredentialsApi* | [**get_credential_by_id**](docs/ConnectorCredentialsApi.md#get_credential_by_id) | **GET** /v3/connectors/{provider}/creds/{id} | Get credential
*ConnectorCredentialsApi* | [**patch_credential_by_id**](docs/ConnectorCredentialsApi.md#patch_credential_by_id) | **PATCH** /v3/connectors/{provider}/creds/{id} | Update a connector credential
*ConnectorsIntegrationsApi* | [**create_connector**](docs/ConnectorsIntegrationsApi.md#create_connector) | **POST** /v3/connectors | Create a connector
*ConnectorsIntegrationsApi* | [**delete_connector_by_provider**](docs/ConnectorsIntegrationsApi.md#delete_connector_by_provider) | **DELETE** /v3/connectors/{provider} | Delete a connector
*ConnectorsIntegrationsApi* | [**detect_provider_by_email**](docs/ConnectorsIntegrationsApi.md#detect_provider_by_email) | **POST** /v3/providers/detect | Detect provider
*ConnectorsIntegrationsApi* | [**get_connector_all**](docs/ConnectorsIntegrationsApi.md#get_connector_all) | **GET** /v3/connectors | List connectors
*ConnectorsIntegrationsApi* | [**get_connector_by_provider**](docs/ConnectorsIntegrationsApi.md#get_connector_by_provider) | **GET** /v3/connectors/{provider} | Get connector
*ConnectorsIntegrationsApi* | [**update_connector_by_provider**](docs/ConnectorsIntegrationsApi.md#update_connector_by_provider) | **PATCH** /v3/connectors/{provider} | Update a connector
*ContactsApi* | [**delete_contact**](docs/ContactsApi.md#delete_contact) | **DELETE** /v3/grants/{grant_id}/contacts/{contact_id} | Delete a contact
*ContactsApi* | [**get_contact**](docs/ContactsApi.md#get_contact) | **GET** /v3/grants/{grant_id}/contacts/{contact_id} | Return a contact
*ContactsApi* | [**list_contact**](docs/ContactsApi.md#list_contact) | **GET** /v3/grants/{grant_id}/contacts | Return all contacts
*ContactsApi* | [**list_contact_groups**](docs/ContactsApi.md#list_contact_groups) | **GET** /v3/grants/{grant_id}/contacts/groups | Return all Contact Groups
*ContactsApi* | [**post_contact**](docs/ContactsApi.md#post_contact) | **POST** /v3/grants/{grant_id}/contacts | Create contact
*ContactsApi* | [**put_contact**](docs/ContactsApi.md#put_contact) | **PUT** /v3/grants/{grant_id}/contacts/{contact_id} | Update a contact
*DataMigrationApi* | [**translate_v2id_to_provider_id**](docs/DataMigrationApi.md#translate_v2id_to_provider_id) | **POST** /v3/migration-tools/translate | Translate v2 Nylas ID into v3 Provider ID
*DraftsApi* | [**delete_drafts_id**](docs/DraftsApi.md#delete_drafts_id) | **DELETE** /v3/grants/{grant_id}/drafts/{draft_id} | Delete a Draft
*DraftsApi* | [**get_draft_id**](docs/DraftsApi.md#get_draft_id) | **GET** /v3/grants/{grant_id}/drafts/{draft_id} | Return a Draft
*DraftsApi* | [**get_drafts**](docs/DraftsApi.md#get_drafts) | **GET** /v3/grants/{grant_id}/drafts | Return all Drafts
*DraftsApi* | [**post_draft**](docs/DraftsApi.md#post_draft) | **POST** /v3/grants/{grant_id}/drafts | Create a Draft
*DraftsApi* | [**put_drafts_id**](docs/DraftsApi.md#put_drafts_id) | **PUT** /v3/grants/{grant_id}/drafts/{draft_id} | Update a draft
*DraftsApi* | [**send_draft_id**](docs/DraftsApi.md#send_draft_id) | **POST** /v3/grants/{grant_id}/drafts/{draft_id} | Send a Draft
*EventsApi* | [**batch_events**](docs/EventsApi.md#batch_events) | **POST** /v3/grants/{grant_id}/events/batch | Create, update, and delete events in a batch
*EventsApi* | [**create_event**](docs/EventsApi.md#create_event) | **POST** /v3/grants/{grant_id}/events | Create an event
*EventsApi* | [**delete_events_id**](docs/EventsApi.md#delete_events_id) | **DELETE** /v3/grants/{grant_id}/events/{event_id} | Delete an event
*EventsApi* | [**get_all_events**](docs/EventsApi.md#get_all_events) | **GET** /v3/grants/{grant_id}/events | Return all events
*EventsApi* | [**get_events_id**](docs/EventsApi.md#get_events_id) | **GET** /v3/grants/{grant_id}/events/{event_id} | Return an event
*EventsApi* | [**import_events**](docs/EventsApi.md#import_events) | **GET** /v3/grants/{grant_id}/events/import | Import events
*EventsApi* | [**put_events_id**](docs/EventsApi.md#put_events_id) | **PUT** /v3/grants/{grant_id}/events/{event_id} | Update an event
*EventsApi* | [**send_rsvp**](docs/EventsApi.md#send_rsvp) | **POST** /v3/grants/{grant_id}/events/{event_id}/send-rsvp | Send RSVP
*FoldersApi* | [**delete_folders_id**](docs/FoldersApi.md#delete_folders_id) | **DELETE** /v3/grants/{grant_id}/folders/{folder_id} | Delete a Folder
*FoldersApi* | [**get_folder**](docs/FoldersApi.md#get_folder) | **GET** /v3/grants/{grant_id}/folders | Return all folders
*FoldersApi* | [**get_folders_id**](docs/FoldersApi.md#get_folders_id) | **GET** /v3/grants/{grant_id}/folders/{folder_id} | Return a Folder
*FoldersApi* | [**post_folder**](docs/FoldersApi.md#post_folder) | **POST** /v3/grants/{grant_id}/folders | Create a Folder
*FoldersApi* | [**put_folders_id**](docs/FoldersApi.md#put_folders_id) | **PUT** /v3/grants/{grant_id}/folders/{folder_id} | Update a folder
*GrantLevelTemplatesApi* | [**create_grant_level_template**](docs/GrantLevelTemplatesApi.md#create_grant_level_template) | **POST** /v3/grants/{grant_id}/templates | Create a template
*GrantLevelTemplatesApi* | [**delete_grant_level_template**](docs/GrantLevelTemplatesApi.md#delete_grant_level_template) | **DELETE** /v3/grants/{grant_id}/templates/{template_id} | Delete a template
*GrantLevelTemplatesApi* | [**get_grant_level_template**](docs/GrantLevelTemplatesApi.md#get_grant_level_template) | **GET** /v3/grants/{grant_id}/templates/{template_id} | Return a template
*GrantLevelTemplatesApi* | [**get_grant_level_templates**](docs/GrantLevelTemplatesApi.md#get_grant_level_templates) | **GET** /v3/grants/{grant_id}/templates | Return all templates
*GrantLevelTemplatesApi* | [**render_grant_level_template**](docs/GrantLevelTemplatesApi.md#render_grant_level_template) | **POST** /v3/grants/{grant_id}/templates/{template_id}/render | Render a template
*GrantLevelTemplatesApi* | [**render_grant_level_template_html**](docs/GrantLevelTemplatesApi.md#render_grant_level_template_html) | **POST** /v3/grants/{grant_id}/templates/render | Render template as HTML
*GrantLevelTemplatesApi* | [**update_grant_level_template**](docs/GrantLevelTemplatesApi.md#update_grant_level_template) | **PUT** /v3/grants/{grant_id}/templates/{template_id} | Update a template
*GrantLevelWorkflowsApi* | [**create_grant_workflow**](docs/GrantLevelWorkflowsApi.md#create_grant_workflow) | **POST** /v3/grants/{grant_id}/workflows | Create a workflow
*GrantLevelWorkflowsApi* | [**delete_grant_workflow**](docs/GrantLevelWorkflowsApi.md#delete_grant_workflow) | **DELETE** /v3/grants/{grant_id}/workflows/{workflow_id} | Delete a workflow
*GrantLevelWorkflowsApi* | [**get_grant_workflow**](docs/GrantLevelWorkflowsApi.md#get_grant_workflow) | **GET** /v3/grants/{grant_id}/workflows/{workflow_id} | Get a workflow
*GrantLevelWorkflowsApi* | [**list_grant_workflows**](docs/GrantLevelWorkflowsApi.md#list_grant_workflows) | **GET** /v3/grants/{grant_id}/workflows | Return all workflows
*GrantLevelWorkflowsApi* | [**update_grant_workflow**](docs/GrantLevelWorkflowsApi.md#update_grant_workflow) | **PUT** /v3/grants/{grant_id}/workflows/{workflow_id} | Update a workflow
*GroupEventsApi* | [**create_group_event**](docs/GroupEventsApi.md#create_group_event) | **POST** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id}/group-events | Create group event
*GroupEventsApi* | [**delete_group_event**](docs/GroupEventsApi.md#delete_group_event) | **DELETE** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id}/group-events/{event_id} | Delete a group event
*GroupEventsApi* | [**get_group_events**](docs/GroupEventsApi.md#get_group_events) | **GET** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id}/group-events | Get all group events
*GroupEventsApi* | [**import_group_events**](docs/GroupEventsApi.md#import_group_events) | **POST** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id}/import-group-events | Import group events
*GroupEventsApi* | [**put_group_event**](docs/GroupEventsApi.md#put_group_event) | **PUT** /v3/grants/{grant_id}/scheduling/configurations/{configuration_id}/group-events/{event_id} | Update a group event
*GroupEventsApi* | [**validate_time_slot**](docs/GroupEventsApi.md#validate_time_slot) | **POST** /v3/scheduling/configurations/{configuration_id}/group-events/validate-timeslot | Validate time slot
*IAMCredentialsApi* | [**create_iam_credential**](docs/IAMCredentialsApi.md#create_iam_credential) | **POST** /v3/iam/principals/{principal_id}/credentials | Create IAM credential
*IAMCredentialsApi* | [**delete_iam_credential**](docs/IAMCredentialsApi.md#delete_iam_credential) | **DELETE** /v3/iam/principals/{principal_id}/credentials/{credential_id} | Delete IAM credential
*IAMCredentialsApi* | [**get_iam_credential**](docs/IAMCredentialsApi.md#get_iam_credential) | **GET** /v3/iam/principals/{principal_id}/credentials/{credential_id} | Get IAM credential
*IAMCredentialsApi* | [**list_iam_credentials**](docs/IAMCredentialsApi.md#list_iam_credentials) | **GET** /v3/iam/principals/{principal_id}/credentials | List IAM credentials
*IAMCredentialsApi* | [**update_iam_credential**](docs/IAMCredentialsApi.md#update_iam_credential) | **PATCH** /v3/iam/principals/{principal_id}/credentials/{credential_id} | Update IAM credential
*IAMPrincipalsApi* | [**create_iam_principal**](docs/IAMPrincipalsApi.md#create_iam_principal) | **POST** /v3/iam/principals | Create IAM principal
*IAMPrincipalsApi* | [**delete_iam_principal**](docs/IAMPrincipalsApi.md#delete_iam_principal) | **DELETE** /v3/iam/principals/{principal_id} | Delete IAM principal
*IAMPrincipalsApi* | [**get_iam_principal**](docs/IAMPrincipalsApi.md#get_iam_principal) | **GET** /v3/iam/principals/{principal_id} | Get IAM principal
*IAMPrincipalsApi* | [**list_iam_principals**](docs/IAMPrincipalsApi.md#list_iam_principals) | **GET** /v3/iam/principals | List IAM principals
*IAMPrincipalsApi* | [**update_iam_principal**](docs/IAMPrincipalsApi.md#update_iam_principal) | **PATCH** /v3/iam/principals/{principal_id} | Update IAM principal
*ListsApi* | [**add_list_items**](docs/ListsApi.md#add_list_items) | **POST** /v3/lists/{list_id}/items | Add items to a list
*ListsApi* | [**create_list**](docs/ListsApi.md#create_list) | **POST** /v3/lists | Create a list
*ListsApi* | [**delete_list**](docs/ListsApi.md#delete_list) | **DELETE** /v3/lists/{list_id} | Delete a list
*ListsApi* | [**get_list**](docs/ListsApi.md#get_list) | **GET** /v3/lists/{list_id} | Get a list
*ListsApi* | [**list_list_items**](docs/ListsApi.md#list_list_items) | **GET** /v3/lists/{list_id}/items | List items in a list
*ListsApi* | [**list_lists**](docs/ListsApi.md#list_lists) | **GET** /v3/lists | List lists
*ListsApi* | [**remove_list_items**](docs/ListsApi.md#remove_list_items) | **DELETE** /v3/lists/{list_id}/items | Remove items from a list
*ListsApi* | [**update_list**](docs/ListsApi.md#update_list) | **PUT** /v3/lists/{list_id} | Update a list
*ManageAPIKeysApi* | [**create_api_key**](docs/ManageAPIKeysApi.md#create_api_key) | **POST** /v3/admin/applications/{application_id}/api-keys | Create API key
*ManageAPIKeysApi* | [**delete_api_key**](docs/ManageAPIKeysApi.md#delete_api_key) | **DELETE** /v3/admin/applications/{application_id}/api-keys/{api_key_id} | Delete API key
*ManageAPIKeysApi* | [**get_api_key**](docs/ManageAPIKeysApi.md#get_api_key) | **GET** /v3/admin/applications/{application_id}/api-keys/{api_key_id} | Get API key
*ManageAPIKeysApi* | [**get_api_keys**](docs/ManageAPIKeysApi.md#get_api_keys) | **GET** /v3/admin/applications/{application_id}/api-keys | Get all API keys
*ManageDomainsApi* | [**create_domain**](docs/ManageDomainsApi.md#create_domain) | **POST** /v3/domains | Create domain
*ManageDomainsApi* | [**delete_domain**](docs/ManageDomainsApi.md#delete_domain) | **DELETE** /v3/domains/{domain_id} | Delete domain
*ManageDomainsApi* | [**get_domain**](docs/ManageDomainsApi.md#get_domain) | **GET** /v3/domains/{domain_id} | Get domain
*ManageDomainsApi* | [**get_domain_info**](docs/ManageDomainsApi.md#get_domain_info) | **POST** /v3/domains/{domain_id}/info | Get domain info
*ManageDomainsApi* | [**list_domains**](docs/ManageDomainsApi.md#list_domains) | **GET** /v3/domains | List domains
*ManageDomainsApi* | [**update_domain**](docs/ManageDomainsApi.md#update_domain) | **PUT** /v3/domains/{domain_id} | Update domain
*ManageDomainsApi* | [**verify_domain**](docs/ManageDomainsApi.md#verify_domain) | **POST** /v3/domains/{domain_id}/verify | Verify domain
*ManageGrantsApi* | [**byo_auth**](docs/ManageGrantsApi.md#byo_auth) | **POST** /v3/connect/custom | Bring Your Own Authentication
*ManageGrantsApi* | [**delete_grant_by_id**](docs/ManageGrantsApi.md#delete_grant_by_id) | **DELETE** /v3/grants/{grantId} | Delete a grant
*ManageGrantsApi* | [**delete_grant_setting**](docs/ManageGrantsApi.md#delete_grant_setting) | **DELETE** /v3/grants/{grant_id}/settings/{setting_name} | Delete a grant setting
*ManageGrantsApi* | [**get_all_grants**](docs/ManageGrantsApi.md#get_all_grants) | **GET** /v3/grants | Return all grants
*ManageGrantsApi* | [**get_grant_by_access_token**](docs/ManageGrantsApi.md#get_grant_by_access_token) | **GET** /v3/grants/me | Get current grant
*ManageGrantsApi* | [**get_grant_by_id**](docs/ManageGrantsApi.md#get_grant_by_id) | **GET** /v3/grants/{grantId} | Get a grant
*ManageGrantsApi* | [**get_grant_setting**](docs/ManageGrantsApi.md#get_grant_setting) | **GET** /v3/grants/{grant_id}/settings/{setting_name} | Get a grant setting
*ManageGrantsApi* | [**get_grant_settings**](docs/ManageGrantsApi.md#get_grant_settings) | **GET** /v3/grants/{grant_id}/settings | Get grant settings
*ManageGrantsApi* | [**patch_grant_by_id**](docs/ManageGrantsApi.md#patch_grant_by_id) | **PATCH** /v3/grants/{grantId} | Update a grant
*ManageGrantsApi* | [**put_grant_setting**](docs/ManageGrantsApi.md#put_grant_setting) | **PUT** /v3/grants/{grant_id}/settings/{setting_name} | Create or replace a grant setting
*MessagesApi* | [**clean_messages**](docs/MessagesApi.md#clean_messages) | **PUT** /v3/grants/{grant_id}/messages/clean | Clean messages
*MessagesApi* | [**delete_a_scheduled_message**](docs/MessagesApi.md#delete_a_scheduled_message) | **DELETE** /v3/grants/{grant_id}/messages/schedules/{scheduleId} | Cancel a scheduled message
*MessagesApi* | [**delete_message**](docs/MessagesApi.md#delete_message) | **DELETE** /v3/grants/{grant_id}/messages/{message_id} | Delete a message
*MessagesApi* | [**get_messages**](docs/MessagesApi.md#get_messages) | **GET** /v3/grants/{grant_id}/messages | Return all Messages
*MessagesApi* | [**get_messages_id**](docs/MessagesApi.md#get_messages_id) | **GET** /v3/grants/{grant_id}/messages/{message_id} | Return a Message
*MessagesApi* | [**get_schedule_by_id**](docs/MessagesApi.md#get_schedule_by_id) | **GET** /v3/grants/{grant_id}/messages/schedules/{scheduleId} | Return a scheduled message
*MessagesApi* | [**get_schedules**](docs/MessagesApi.md#get_schedules) | **GET** /v3/grants/{grant_id}/messages/schedules | Return scheduled messages
*MessagesApi* | [**put_messages_id**](docs/MessagesApi.md#put_messages_id) | **PUT** /v3/grants/{grant_id}/messages/{message_id} | Update message attributes
*MessagesApi* | [**send_message**](docs/MessagesApi.md#send_message) | **POST** /v3/grants/{grant_id}/messages/send | Send a Message
*NotetakerApi* | [**cancel_notetaker**](docs/NotetakerApi.md#cancel_notetaker) | **DELETE** /v3/grants/{grant_id}/notetakers/{notetaker_id}/cancel | Cancel Notetaker before it joins
*NotetakerApi* | [**delete_notetaker**](docs/NotetakerApi.md#delete_notetaker) | **DELETE** /v3/grants/{grant_id}/notetakers/{notetaker_id} | Delete a Notetaker
*NotetakerApi* | [**get_all_notetakers**](docs/NotetakerApi.md#get_all_notetakers) | **GET** /v3/grants/{grant_id}/notetakers | Return all Notetakers
*NotetakerApi* | [**get_notetaker**](docs/NotetakerApi.md#get_notetaker) | **GET** /v3/grants/{grant_id}/notetakers/{notetaker_id} | Return a Notetaker
*NotetakerApi* | [**get_notetaker_history**](docs/NotetakerApi.md#get_notetaker_history) | **GET** /v3/grants/{grant_id}/notetakers/{notetaker_id}/history | Return Notetaker history
*NotetakerApi* | [**get_notetaker_media**](docs/NotetakerApi.md#get_notetaker_media) | **GET** /v3/grants/{grant_id}/notetakers/{notetaker_id}/media | Return Notetaker media links
*NotetakerApi* | [**invite_notetaker**](docs/NotetakerApi.md#invite_notetaker) | **POST** /v3/grants/{grant_id}/notetakers | Invite Notetaker to meeting
*NotetakerApi* | [**post_notetaker_leave**](docs/NotetakerApi.md#post_notetaker_leave) | **POST** /v3/grants/{grant_id}/notetakers/{notetaker_id}/leave | Remove Notetaker from meeting
*NotetakerApi* | [**update_notetaker**](docs/NotetakerApi.md#update_notetaker) | **PATCH** /v3/grants/{grant_id}/notetakers/{notetaker_id} | Update scheduled Notetaker
*NotetakerConfigurationsApi* | [**create_notetaker_config**](docs/NotetakerConfigurationsApi.md#create_notetaker_config) | **POST** /v3/notetakers/configs | Create a Notetaker Configuration
*NotetakerConfigurationsApi* | [**delete_notetaker_config**](docs/NotetakerConfigurationsApi.md#delete_notetaker_config) | **DELETE** /v3/notetakers/configs/{config_id} | Delete a Notetaker Configuration
*NotetakerConfigurationsApi* | [**get_all_notetaker_configs**](docs/NotetakerConfigurationsApi.md#get_all_notetaker_configs) | **GET** /v3/notetakers/configs | Return all Notetaker Configurations
*NotetakerConfigurationsApi* | [**get_notetaker_config**](docs/NotetakerConfigurationsApi.md#get_notetaker_config) | **GET** /v3/notetakers/configs/{config_id} | Return a Notetaker Configuration
*NotetakerConfigurationsApi* | [**update_notetaker_config**](docs/NotetakerConfigurationsApi.md#update_notetaker_config) | **PATCH** /v3/notetakers/configs/{config_id} | Update a Notetaker Configuration
*PoliciesApi* | [**create_policy**](docs/PoliciesApi.md#create_policy) | **POST** /v3/policies | Create a policy
*PoliciesApi* | [**delete_policy**](docs/PoliciesApi.md#delete_policy) | **DELETE** /v3/policies/{policy_id} | Delete a policy
*PoliciesApi* | [**get_policy**](docs/PoliciesApi.md#get_policy) | **GET** /v3/policies/{policy_id} | Get a policy
*PoliciesApi* | [**list_policies**](docs/PoliciesApi.md#list_policies) | **GET** /v3/policies | List policies
*PoliciesApi* | [**update_policy**](docs/PoliciesApi.md#update_policy) | **PUT** /v3/policies/{policy_id} | Update a policy
*PubSubNotificationsApi* | [**create_pubsub_channel**](docs/PubSubNotificationsApi.md#create_pubsub_channel) | **POST** /v3/channels/pubsub | Create a Pub/Sub channel
*PubSubNotificationsApi* | [**delete_pubsub_by_id**](docs/PubSubNotificationsApi.md#delete_pubsub_by_id) | **DELETE** /v3/channels/pubsub/{id} | Delete a specific Pub/Sub channel
*PubSubNotificationsApi* | [**get_mock_webhook_payload**](docs/PubSubNotificationsApi.md#get_mock_webhook_payload) | **POST** /v3/webhooks/mock-payload | Get mock notification payload
*PubSubNotificationsApi* | [**get_pubsub_by_id**](docs/PubSubNotificationsApi.md#get_pubsub_by_id) | **GET** /v3/channels/pubsub/{id} | Get a specific Pub/Sub channel
*PubSubNotificationsApi* | [**get_pubsub_channels**](docs/PubSubNotificationsApi.md#get_pubsub_channels) | **GET** /v3/channels/pubsub | Get Pub/Sub channels for an application
*PubSubNotificationsApi* | [**put_pubsub_by_id**](docs/PubSubNotificationsApi.md#put_pubsub_by_id) | **PUT** /v3/channels/pubsub/{id} | Update a Pub/Sub channel
*RoomResourcesApi* | [**list_room_resources**](docs/RoomResourcesApi.md#list_room_resources) | **GET** /v3/grants/{grant_id}/resources | Return room resource information
*RulesApi* | [**create_rule**](docs/RulesApi.md#create_rule) | **POST** /v3/rules | Create a rule
*RulesApi* | [**delete_rule**](docs/RulesApi.md#delete_rule) | **DELETE** /v3/rules/{rule_id} | Delete a rule
*RulesApi* | [**get_rule**](docs/RulesApi.md#get_rule) | **GET** /v3/rules/{rule_id} | Get a rule
*RulesApi* | [**list_rule_evaluations**](docs/RulesApi.md#list_rule_evaluations) | **GET** /v3/grants/{grant_id}/rule-evaluations | List rule evaluations
*RulesApi* | [**list_rules**](docs/RulesApi.md#list_rules) | **GET** /v3/rules | List rules
*RulesApi* | [**update_rule**](docs/RulesApi.md#update_rule) | **PUT** /v3/rules/{rule_id} | Update a rule
*SendAlertsApi* | [**create_send_alert_rule**](docs/SendAlertsApi.md#create_send_alert_rule) | **POST** /v3/alerts/send | Create an alert rule
*SendAlertsApi* | [**delete_send_alert_rule**](docs/SendAlertsApi.md#delete_send_alert_rule) | **DELETE** /v3/alerts/send/{rule_id} | Delete an alert rule
*SendAlertsApi* | [**get_send_alert_rule**](docs/SendAlertsApi.md#get_send_alert_rule) | **GET** /v3/alerts/send/{rule_id} | Return an alert rule
*SendAlertsApi* | [**list_send_alert_rules**](docs/SendAlertsApi.md#list_send_alert_rules) | **GET** /v3/alerts/send | List alert rules
*SendAlertsApi* | [**update_send_alert_rule**](docs/SendAlertsApi.md#update_send_alert_rule) | **PUT** /v3/alerts/send/{rule_id} | Update an alert rule
*SendEventsApi* | [**get_message_send_events**](docs/SendEventsApi.md#get_message_send_events) | **GET** /v3/activity/send/messages/{message_id} | Return a message&#39;s delivery status
*SendEventsApi* | [**get_send_breakdown**](docs/SendEventsApi.md#get_send_breakdown) | **GET** /v3/metrics/send | Return send metrics by domain or sender
*SendEventsApi* | [**get_send_event**](docs/SendEventsApi.md#get_send_event) | **GET** /v3/activity/send/{event_id} | Return a send event
*SendEventsApi* | [**get_send_summary**](docs/SendEventsApi.md#get_send_summary) | **GET** /v3/metrics/send/summary | Return a sending health summary
*SendEventsApi* | [**get_send_timeseries**](docs/SendEventsApi.md#get_send_timeseries) | **GET** /v3/metrics/send/timeseries | Return send metrics over time
*SendEventsApi* | [**list_send_events**](docs/SendEventsApi.md#list_send_events) | **GET** /v3/activity/send | List send events
*SessionsApi* | [**delete_session**](docs/SessionsApi.md#delete_session) | **DELETE** /v3/scheduling/sessions/{session_id} | Delete a session
*SessionsApi* | [**post_sessions**](docs/SessionsApi.md#post_sessions) | **POST** /v3/scheduling/sessions | Create a session
*SignaturesApi* | [**delete_signature**](docs/SignaturesApi.md#delete_signature) | **DELETE** /v3/grants/{grant_id}/signatures/{signature_id} | Delete a signature
*SignaturesApi* | [**get_signature**](docs/SignaturesApi.md#get_signature) | **GET** /v3/grants/{grant_id}/signatures/{signature_id} | Return a signature
*SignaturesApi* | [**list_signatures**](docs/SignaturesApi.md#list_signatures) | **GET** /v3/grants/{grant_id}/signatures | Return all signatures
*SignaturesApi* | [**post_signature**](docs/SignaturesApi.md#post_signature) | **POST** /v3/grants/{grant_id}/signatures | Create a signature
*SignaturesApi* | [**put_signature**](docs/SignaturesApi.md#put_signature) | **PUT** /v3/grants/{grant_id}/signatures/{signature_id} | Update a signature
*SmartComposeApi* | [**post_smart_compose**](docs/SmartComposeApi.md#post_smart_compose) | **POST** /v3/grants/{grant_id}/messages/smart-compose | Compose a message
*SmartComposeApi* | [**post_smart_compose_reply**](docs/SmartComposeApi.md#post_smart_compose_reply) | **POST** /v3/grants/{grant_id}/messages/{message_id}/smart-compose | Compose a reply
*StandaloneNotetakerApi* | [**cancel_standalone_notetaker**](docs/StandaloneNotetakerApi.md#cancel_standalone_notetaker) | **DELETE** /v3/notetakers/{notetaker_id}/cancel | Cancel standalone Notetaker before it joins
*StandaloneNotetakerApi* | [**delete_standalone_notetaker**](docs/StandaloneNotetakerApi.md#delete_standalone_notetaker) | **DELETE** /v3/notetakers/{notetaker_id} | Delete a standalone Notetaker
*StandaloneNotetakerApi* | [**get_all_standalone_notetakers**](docs/StandaloneNotetakerApi.md#get_all_standalone_notetakers) | **GET** /v3/notetakers | Return all standalone Notetakers
*StandaloneNotetakerApi* | [**get_standalone_notetaker**](docs/StandaloneNotetakerApi.md#get_standalone_notetaker) | **GET** /v3/notetakers/{notetaker_id} | Return a standalone Notetaker
*StandaloneNotetakerApi* | [**get_standalone_notetaker_history**](docs/StandaloneNotetakerApi.md#get_standalone_notetaker_history) | **GET** /v3/notetakers/{notetaker_id}/history | Return standalone Notetaker history
*StandaloneNotetakerApi* | [**get_standalone_notetaker_media**](docs/StandaloneNotetakerApi.md#get_standalone_notetaker_media) | **GET** /v3/notetakers/{notetaker_id}/media | Return standalone Notetaker media links
*StandaloneNotetakerApi* | [**invite_standalone_notetaker**](docs/StandaloneNotetakerApi.md#invite_standalone_notetaker) | **POST** /v3/notetakers | Invite standalone Notetaker to meeting
*StandaloneNotetakerApi* | [**post_standalone_notetaker_leave**](docs/StandaloneNotetakerApi.md#post_standalone_notetaker_leave) | **POST** /v3/notetakers/{notetaker_id}/leave | Remove standalone Notetaker from meeting
*StandaloneNotetakerApi* | [**update_standalone_notetaker**](docs/StandaloneNotetakerApi.md#update_standalone_notetaker) | **PATCH** /v3/notetakers/{notetaker_id} | Update standalone Notetaker
*ThreadsApi* | [**delete_threads_id**](docs/ThreadsApi.md#delete_threads_id) | **DELETE** /v3/grants/{grant_id}/threads/{thread_id} | Delete a thread
*ThreadsApi* | [**get_threads**](docs/ThreadsApi.md#get_threads) | **GET** /v3/grants/{grant_id}/threads | Return all threads
*ThreadsApi* | [**get_threads_id**](docs/ThreadsApi.md#get_threads_id) | **GET** /v3/grants/{grant_id}/threads/{thread_id} | Return a thread
*ThreadsApi* | [**put_threads_id**](docs/ThreadsApi.md#put_threads_id) | **PUT** /v3/grants/{grant_id}/threads/{thread_id} | Update a thread
*TrackingEventsApi* | [**get_message_tracking_events**](docs/TrackingEventsApi.md#get_message_tracking_events) | **GET** /v3/activity/tracking/messages/{message_id} | Return a message&#39;s opens and clicks
*TrackingEventsApi* | [**get_tracking_breakdown**](docs/TrackingEventsApi.md#get_tracking_breakdown) | **GET** /v3/metrics/tracking | Return engagement by domain or sender
*TrackingEventsApi* | [**get_tracking_event**](docs/TrackingEventsApi.md#get_tracking_event) | **GET** /v3/activity/tracking/{event_id} | Return a tracking event
*TrackingEventsApi* | [**get_tracking_summary**](docs/TrackingEventsApi.md#get_tracking_summary) | **GET** /v3/metrics/tracking/summary | Return an engagement summary
*TrackingEventsApi* | [**get_tracking_timeseries**](docs/TrackingEventsApi.md#get_tracking_timeseries) | **GET** /v3/metrics/tracking/timeseries | Return engagement over time
*TrackingEventsApi* | [**list_tracking_events**](docs/TrackingEventsApi.md#list_tracking_events) | **GET** /v3/activity/tracking | List tracking events
*TransactionalSendApi* | [**send_transactional_email**](docs/TransactionalSendApi.md#send_transactional_email) | **POST** /v3/domains/{domain_name}/messages/send | Send a transactional email
*WebhookNotificationsApi* | [**delete_webhook_by_id**](docs/WebhookNotificationsApi.md#delete_webhook_by_id) | **DELETE** /v3/webhooks/{id} | Delete a webhook destination
*WebhookNotificationsApi* | [**get_mock_webhook_payload**](docs/WebhookNotificationsApi.md#get_mock_webhook_payload) | **POST** /v3/webhooks/mock-payload | Get mock notification payload
*WebhookNotificationsApi* | [**get_webhook_by_id**](docs/WebhookNotificationsApi.md#get_webhook_by_id) | **GET** /v3/webhooks/{id} | Get the destinations for an application by webhook ID
*WebhookNotificationsApi* | [**get_webhook_destinations_application**](docs/WebhookNotificationsApi.md#get_webhook_destinations_application) | **GET** /v3/webhooks | Get destinations for an application
*WebhookNotificationsApi* | [**post_new_secret**](docs/WebhookNotificationsApi.md#post_new_secret) | **POST** /v3/webhooks/rotate-secret/{id} | Rotate a webhook secret
*WebhookNotificationsApi* | [**post_webhook_destinations**](docs/WebhookNotificationsApi.md#post_webhook_destinations) | **POST** /v3/webhooks | Create a webhook destination
*WebhookNotificationsApi* | [**put_webhook_by_id**](docs/WebhookNotificationsApi.md#put_webhook_by_id) | **PUT** /v3/webhooks/{id} | Update a webhook destination
*WebhookNotificationsApi* | [**send_test_event**](docs/WebhookNotificationsApi.md#send_test_event) | **POST** /v3/webhooks/send-test-event | Send test event
*WorkspacesApi* | [**autogroup_workspace**](docs/WorkspacesApi.md#autogroup_workspace) | **POST** /v3/workspaces/auto-group | Auto-group grants
*WorkspacesApi* | [**create_workspace**](docs/WorkspacesApi.md#create_workspace) | **POST** /v3/workspaces | Create a workspace
*WorkspacesApi* | [**delete_workspace**](docs/WorkspacesApi.md#delete_workspace) | **DELETE** /v3/workspaces/{workspace_id} | Delete a workspace
*WorkspacesApi* | [**get_all_workspaces**](docs/WorkspacesApi.md#get_all_workspaces) | **GET** /v3/workspaces | Return all workspaces
*WorkspacesApi* | [**get_workspace**](docs/WorkspacesApi.md#get_workspace) | **GET** /v3/workspaces/{workspace_id} | Return a workspace
*WorkspacesApi* | [**manually_assign_workspace**](docs/WorkspacesApi.md#manually_assign_workspace) | **POST** /v3/workspaces/{workspace_id}/manual-assign | Update workspace assignments
*WorkspacesApi* | [**update_workspace**](docs/WorkspacesApi.md#update_workspace) | **PATCH** /v3/workspaces/{workspace_id} | Update a workspace
*V2RedirectsApi* | [**v2_redirect**](docs/V2RedirectsApi.md#v2_redirect) | **GET** /v3/scheduling/should-redirect/{v2_scheduler_slug} | Redirect v2 Scheduling Page


## Documentation For Models

 - [AddCallbackUri200Response](docs/AddCallbackUri200Response.md)
 - [AddCallbackUriRequest](docs/AddCallbackUriRequest.md)
 - [AddListItemsRequest](docs/AddListItemsRequest.md)
 - [AdminConsent](docs/AdminConsent.md)
 - [AlertRule](docs/AlertRule.md)
 - [AlertRuleRequest](docs/AlertRuleRequest.md)
 - [AmazonSnsInputPayload](docs/AmazonSnsInputPayload.md)
 - [AndroidCallbackwSettings](docs/AndroidCallbackwSettings.md)
 - [AndroidCallbackwSettingsSettings](docs/AndroidCallbackwSettingsSettings.md)
 - [Appearance](docs/Appearance.md)
 - [ApplicationObject](docs/ApplicationObject.md)
 - [ApplicationObjectBranding](docs/ApplicationObjectBranding.md)
 - [ApplicationObjectCallbackUrisInner](docs/ApplicationObjectCallbackUrisInner.md)
 - [ApplicationObjectHostedAuthentication](docs/ApplicationObjectHostedAuthentication.md)
 - [ApplicationObjectIdpSettings](docs/ApplicationObjectIdpSettings.md)
 - [Attachment](docs/Attachment.md)
 - [AttachmentMetadata](docs/AttachmentMetadata.md)
 - [AttachmentTransactionalSend](docs/AttachmentTransactionalSend.md)
 - [AutoConferencing](docs/AutoConferencing.md)
 - [AutoConferencingAutocreate](docs/AutoConferencingAutocreate.md)
 - [AutodetectObject](docs/AutodetectObject.md)
 - [AutogroupWorkspace200Response](docs/AutogroupWorkspace200Response.md)
 - [AutogroupWorkspace200ResponseData](docs/AutogroupWorkspace200ResponseData.md)
 - [AutogroupWorkspace429Response](docs/AutogroupWorkspace429Response.md)
 - [AutogroupWorkspaceRequest](docs/AutogroupWorkspaceRequest.md)
 - [AvailabilityBuffer](docs/AvailabilityBuffer.md)
 - [AvailabilityOpenHours](docs/AvailabilityOpenHours.md)
 - [AvailabilityResponse](docs/AvailabilityResponse.md)
 - [AvailabilityRules](docs/AvailabilityRules.md)
 - [AvailabilitySpecificTimeAvailability](docs/AvailabilitySpecificTimeAvailability.md)
 - [AvailabilityTimeSlot](docs/AvailabilityTimeSlot.md)
 - [BatchEventOperation](docs/BatchEventOperation.md)
 - [Booking](docs/Booking.md)
 - [BookingCancelled](docs/BookingCancelled.md)
 - [BookingConfirm](docs/BookingConfirm.md)
 - [BookingConfirmed](docs/BookingConfirmed.md)
 - [BookingConfirmedData](docs/BookingConfirmedData.md)
 - [BookingConfirmedDataOrganizer](docs/BookingConfirmedDataOrganizer.md)
 - [BookingCreate](docs/BookingCreate.md)
 - [BookingCreateAdditionalGuestsInner](docs/BookingCreateAdditionalGuestsInner.md)
 - [BookingCreateGuest](docs/BookingCreateGuest.md)
 - [BookingCreateParticipantsInner](docs/BookingCreateParticipantsInner.md)
 - [BookingOrganizer](docs/BookingOrganizer.md)
 - [BookingUpdate](docs/BookingUpdate.md)
 - [BookingUpdateGroup](docs/BookingUpdateGroup.md)
 - [BookingUpdateGuest](docs/BookingUpdateGuest.md)
 - [ByoAuth201Response](docs/ByoAuth201Response.md)
 - [ByoAuthRequest](docs/ByoAuthRequest.md)
 - [Calendar](docs/Calendar.md)
 - [CalendarCommon](docs/CalendarCommon.md)
 - [CalendarSync](docs/CalendarSync.md)
 - [CalendarSyncRules](docs/CalendarSyncRules.md)
 - [CalendarSyncRulesEventSelectionInner](docs/CalendarSyncRulesEventSelectionInner.md)
 - [CalendarSyncRulesParticipantFilter](docs/CalendarSyncRulesParticipantFilter.md)
 - [CleanMessagesRequest](docs/CleanMessagesRequest.md)
 - [ClientCredentials](docs/ClientCredentials.md)
 - [CommonResponse](docs/CommonResponse.md)
 - [CommonResponseWithCursor](docs/CommonResponseWithCursor.md)
 - [CompleteAttachmentUploadSession200Response](docs/CompleteAttachmentUploadSession200Response.md)
 - [CompleteAttachmentUploadSession200ResponseData](docs/CompleteAttachmentUploadSession200ResponseData.md)
 - [CompleteAttachmentUploadSession404Response](docs/CompleteAttachmentUploadSession404Response.md)
 - [CompleteAttachmentUploadSession404ResponseError](docs/CompleteAttachmentUploadSession404ResponseError.md)
 - [CompleteAttachmentUploadSession409Response](docs/CompleteAttachmentUploadSession409Response.md)
 - [CompleteAttachmentUploadSession409ResponseError](docs/CompleteAttachmentUploadSession409ResponseError.md)
 - [CompleteAttachmentUploadSession410Response](docs/CompleteAttachmentUploadSession410Response.md)
 - [CompleteAttachmentUploadSession410ResponseError](docs/CompleteAttachmentUploadSession410ResponseError.md)
 - [CompleteAttachmentUploadSession422Response](docs/CompleteAttachmentUploadSession422Response.md)
 - [CompleteAttachmentUploadSession422ResponseError](docs/CompleteAttachmentUploadSession422ResponseError.md)
 - [ConfigResolution](docs/ConfigResolution.md)
 - [ConfigResolutionFieldsValue](docs/ConfigResolutionFieldsValue.md)
 - [ConfigResolutionFieldsValueNormalization](docs/ConfigResolutionFieldsValueNormalization.md)
 - [ConfigResolutionFieldsValueNormalizationDependency](docs/ConfigResolutionFieldsValueNormalizationDependency.md)
 - [ConfigResolutionLayersInner](docs/ConfigResolutionLayersInner.md)
 - [Configuration](docs/Configuration.md)
 - [Configuration2](docs/Configuration2.md)
 - [ConfigurationAppearance](docs/ConfigurationAppearance.md)
 - [ConfigurationAvailability](docs/ConfigurationAvailability.md)
 - [ConfigurationAvailabilityOpenHours](docs/ConfigurationAvailabilityOpenHours.md)
 - [ConfigurationAvailabilityRules](docs/ConfigurationAvailabilityRules.md)
 - [ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner](docs/ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner.md)
 - [ConfigurationEventBooking](docs/ConfigurationEventBooking.md)
 - [ConfigurationEventBookingRemindersInner](docs/ConfigurationEventBookingRemindersInner.md)
 - [ConfigurationParticipants](docs/ConfigurationParticipants.md)
 - [ConfigurationParticipantsAvailability](docs/ConfigurationParticipantsAvailability.md)
 - [ConfigurationParticipantsBooking](docs/ConfigurationParticipantsBooking.md)
 - [ConfigurationParticipantsSpecificTimeAvailabilityInner](docs/ConfigurationParticipantsSpecificTimeAvailabilityInner.md)
 - [ConfigurationScheduler](docs/ConfigurationScheduler.md)
 - [ConfigurationSchedulerAdditionalFields](docs/ConfigurationSchedulerAdditionalFields.md)
 - [ConfigurationSchedulerEmailTemplate](docs/ConfigurationSchedulerEmailTemplate.md)
 - [ConfigurationSchedulerEmailTemplateBookingConfirmed](docs/ConfigurationSchedulerEmailTemplateBookingConfirmed.md)
 - [ConfigurationSchedulerNotetakerSettings](docs/ConfigurationSchedulerNotetakerSettings.md)
 - [ConfigurationUpdate](docs/ConfigurationUpdate.md)
 - [ConnectorObject](docs/ConnectorObject.md)
 - [ConnectorOverride](docs/ConnectorOverride.md)
 - [Contact](docs/Contact.md)
 - [ContactConflictError](docs/ContactConflictError.md)
 - [ContactConflictErrorError](docs/ContactConflictErrorError.md)
 - [ContactEmail](docs/ContactEmail.md)
 - [ContactGroup](docs/ContactGroup.md)
 - [ContactGroupId](docs/ContactGroupId.md)
 - [ContactImAddress](docs/ContactImAddress.md)
 - [ContactPhoneNumber](docs/ContactPhoneNumber.md)
 - [ContactPhysicalAddress](docs/ContactPhysicalAddress.md)
 - [ContactSource](docs/ContactSource.md)
 - [ContactWebPage](docs/ContactWebPage.md)
 - [ContactWithPicture](docs/ContactWithPicture.md)
 - [Counts](docs/Counts.md)
 - [CreateApiKey200Response](docs/CreateApiKey200Response.md)
 - [CreateApiKey200ResponseData](docs/CreateApiKey200ResponseData.md)
 - [CreateApiKeyRequest](docs/CreateApiKeyRequest.md)
 - [CreateAppLevelTemplateRequest](docs/CreateAppLevelTemplateRequest.md)
 - [CreateAttachmentUploadSession201Response](docs/CreateAttachmentUploadSession201Response.md)
 - [CreateAttachmentUploadSession201ResponseData](docs/CreateAttachmentUploadSession201ResponseData.md)
 - [CreateAttachmentUploadSession400Response](docs/CreateAttachmentUploadSession400Response.md)
 - [CreateAttachmentUploadSession400ResponseError](docs/CreateAttachmentUploadSession400ResponseError.md)
 - [CreateAttachmentUploadSession401Response](docs/CreateAttachmentUploadSession401Response.md)
 - [CreateAttachmentUploadSession401ResponseError](docs/CreateAttachmentUploadSession401ResponseError.md)
 - [CreateAttachmentUploadSession404Response](docs/CreateAttachmentUploadSession404Response.md)
 - [CreateAttachmentUploadSession404ResponseError](docs/CreateAttachmentUploadSession404ResponseError.md)
 - [CreateAttachmentUploadSession500Response](docs/CreateAttachmentUploadSession500Response.md)
 - [CreateAttachmentUploadSession500ResponseError](docs/CreateAttachmentUploadSession500ResponseError.md)
 - [CreateAttachmentUploadSessionRequest](docs/CreateAttachmentUploadSessionRequest.md)
 - [CreateCalendarRequest](docs/CreateCalendarRequest.md)
 - [CreateConnector201Response](docs/CreateConnector201Response.md)
 - [CreateConnectorRequest](docs/CreateConnectorRequest.md)
 - [CreateCredential201Response](docs/CreateCredential201Response.md)
 - [CreateCredentialRequest](docs/CreateCredentialRequest.md)
 - [CreateDomain200Response](docs/CreateDomain200Response.md)
 - [CreateDomainRequest](docs/CreateDomainRequest.md)
 - [CreateFolder](docs/CreateFolder.md)
 - [CreateGroupEventRequest](docs/CreateGroupEventRequest.md)
 - [CreateGroupEventRequestConferencing](docs/CreateGroupEventRequestConferencing.md)
 - [CreateGroupEventRequestParticipantsInner](docs/CreateGroupEventRequestParticipantsInner.md)
 - [CreateGroupEventRequestWhen](docs/CreateGroupEventRequestWhen.md)
 - [CreateIamCredential200Response](docs/CreateIamCredential200Response.md)
 - [CreateIamPrincipal200Response](docs/CreateIamPrincipal200Response.md)
 - [CreateList201Response](docs/CreateList201Response.md)
 - [CreateListRequest](docs/CreateListRequest.md)
 - [CreateNotetakerConfigRequest](docs/CreateNotetakerConfigRequest.md)
 - [CreatePolicy200Response](docs/CreatePolicy200Response.md)
 - [CreatePolicyRequest](docs/CreatePolicyRequest.md)
 - [CreatePolicyRequestLimits](docs/CreatePolicyRequestLimits.md)
 - [CreatePolicyRequestSpamDetection](docs/CreatePolicyRequestSpamDetection.md)
 - [CreateRule201Response](docs/CreateRule201Response.md)
 - [CreateRuleRequest](docs/CreateRuleRequest.md)
 - [CreateRuleRequestActionsInner](docs/CreateRuleRequestActionsInner.md)
 - [CreateRuleRequestMatch](docs/CreateRuleRequestMatch.md)
 - [CreateRuleRequestMatchConditionsInner](docs/CreateRuleRequestMatchConditionsInner.md)
 - [CreateRuleRequestMatchConditionsInnerValue](docs/CreateRuleRequestMatchConditionsInnerValue.md)
 - [CreateSendAlertRule201Response](docs/CreateSendAlertRule201Response.md)
 - [CreateWorkflowRequest](docs/CreateWorkflowRequest.md)
 - [CreateWorkflowRequestFrom](docs/CreateWorkflowRequestFrom.md)
 - [CreateWorkspace200Response](docs/CreateWorkspace200Response.md)
 - [CreateWorkspaceRequest](docs/CreateWorkspaceRequest.md)
 - [CreatedCredential](docs/CreatedCredential.md)
 - [Credential](docs/Credential.md)
 - [CredentialCreate](docs/CredentialCreate.md)
 - [CredentialObject](docs/CredentialObject.md)
 - [CredentialOverride](docs/CredentialOverride.md)
 - [CredentialOverrideSettings](docs/CredentialOverrideSettings.md)
 - [CredentialUpdate](docs/CredentialUpdate.md)
 - [Data](docs/Data.md)
 - [Data1](docs/Data1.md)
 - [DeleteApiKey200Response](docs/DeleteApiKey200Response.md)
 - [DeleteBookingsId200Response](docs/DeleteBookingsId200Response.md)
 - [DeleteBookingsIdRequest](docs/DeleteBookingsIdRequest.md)
 - [DeleteCredentialById200Response](docs/DeleteCredentialById200Response.md)
 - [DeleteIamPrincipal200Response](docs/DeleteIamPrincipal200Response.md)
 - [DeleteSignature200Response](docs/DeleteSignature200Response.md)
 - [DeleteSignature200ResponseData](docs/DeleteSignature200ResponseData.md)
 - [DestinationInputPayload](docs/DestinationInputPayload.md)
 - [DestinationUpdatePayload](docs/DestinationUpdatePayload.md)
 - [Detail](docs/Detail.md)
 - [DetectProviderByEmail200Response](docs/DetectProviderByEmail200Response.md)
 - [DetectProviderByEmail400Response](docs/DetectProviderByEmail400Response.md)
 - [DetectProviderByEmail400ResponseError](docs/DetectProviderByEmail400ResponseError.md)
 - [DomainObject](docs/DomainObject.md)
 - [DomainVerificationRequest](docs/DomainVerificationRequest.md)
 - [DomainVerificationRequestOptions](docs/DomainVerificationRequestOptions.md)
 - [DomainVerificationResponse](docs/DomainVerificationResponse.md)
 - [DomainVerificationResponseAttempt](docs/DomainVerificationResponseAttempt.md)
 - [DomainVerificationResponseAttemptOptions](docs/DomainVerificationResponseAttemptOptions.md)
 - [Draft](docs/Draft.md)
 - [DraftTrackingOptions](docs/DraftTrackingOptions.md)
 - [Drafts](docs/Drafts.md)
 - [Drafts1](docs/Drafts1.md)
 - [Drafts1AttachmentsInner](docs/Drafts1AttachmentsInner.md)
 - [DraftsAttachmentsInner](docs/DraftsAttachmentsInner.md)
 - [DraftsCustomHeadersInner](docs/DraftsCustomHeadersInner.md)
 - [DraftsTrackingOptions](docs/DraftsTrackingOptions.md)
 - [EWS](docs/EWS.md)
 - [EWS1](docs/EWS1.md)
 - [EWS1Settings](docs/EWS1Settings.md)
 - [EngagementCounts](docs/EngagementCounts.md)
 - [EngagementRates](docs/EngagementRates.md)
 - [Error](docs/Error.md)
 - [Error1](docs/Error1.md)
 - [Error10](docs/Error10.md)
 - [Error10Error](docs/Error10Error.md)
 - [Error11](docs/Error11.md)
 - [Error11Error](docs/Error11Error.md)
 - [Error12](docs/Error12.md)
 - [Error12Error](docs/Error12Error.md)
 - [Error13](docs/Error13.md)
 - [Error13Error](docs/Error13Error.md)
 - [Error13ErrorDetailsInner](docs/Error13ErrorDetailsInner.md)
 - [Error14](docs/Error14.md)
 - [Error14Error](docs/Error14Error.md)
 - [Error1Error](docs/Error1Error.md)
 - [Error2](docs/Error2.md)
 - [Error2Error](docs/Error2Error.md)
 - [Error3](docs/Error3.md)
 - [Error3Error](docs/Error3Error.md)
 - [Error4](docs/Error4.md)
 - [Error4Error](docs/Error4Error.md)
 - [Error5](docs/Error5.md)
 - [Error5Error](docs/Error5Error.md)
 - [Error6](docs/Error6.md)
 - [Error6Error](docs/Error6Error.md)
 - [Error7](docs/Error7.md)
 - [Error7Error](docs/Error7Error.md)
 - [Error8](docs/Error8.md)
 - [Error8Error](docs/Error8Error.md)
 - [Error9](docs/Error9.md)
 - [Error9Error](docs/Error9Error.md)
 - [ErrorError](docs/ErrorError.md)
 - [ErrorErrorDetails](docs/ErrorErrorDetails.md)
 - [ErrorSchema](docs/ErrorSchema.md)
 - [ErrorSchemaError](docs/ErrorSchemaError.md)
 - [EventBatchRequest](docs/EventBatchRequest.md)
 - [EventBatchResult](docs/EventBatchResult.md)
 - [EventBatchResultError](docs/EventBatchResultError.md)
 - [EventCommon](docs/EventCommon.md)
 - [EventCommonCreator](docs/EventCommonCreator.md)
 - [EventConferencingRequest](docs/EventConferencingRequest.md)
 - [EventConferencingResponse](docs/EventConferencingResponse.md)
 - [EventConferencingResponseDetails](docs/EventConferencingResponseDetails.md)
 - [EventCreate](docs/EventCreate.md)
 - [EventDate](docs/EventDate.md)
 - [EventDatespan](docs/EventDatespan.md)
 - [EventParticipantsCreateUpdate](docs/EventParticipantsCreateUpdate.md)
 - [EventParticipantsInner](docs/EventParticipantsInner.md)
 - [EventReminders](docs/EventReminders.md)
 - [EventRemindersCreate](docs/EventRemindersCreate.md)
 - [EventRemindersOverridesInner](docs/EventRemindersOverridesInner.md)
 - [EventResources](docs/EventResources.md)
 - [EventSendRsvp](docs/EventSendRsvp.md)
 - [EventStatus](docs/EventStatus.md)
 - [EventSync](docs/EventSync.md)
 - [EventTime](docs/EventTime.md)
 - [EventTimespan](docs/EventTimespan.md)
 - [EventUpdate](docs/EventUpdate.md)
 - [EventVisibility](docs/EventVisibility.md)
 - [EventWhen](docs/EventWhen.md)
 - [EventWhenResponse](docs/EventWhenResponse.md)
 - [EventWhenResponseAnyOf](docs/EventWhenResponseAnyOf.md)
 - [EventWhenResponseAnyOf1](docs/EventWhenResponseAnyOf1.md)
 - [EventWhenResponseAnyOf2](docs/EventWhenResponseAnyOf2.md)
 - [ExchangeCode](docs/ExchangeCode.md)
 - [ExchangeOauth2TokenRequest](docs/ExchangeOauth2TokenRequest.md)
 - [Folder](docs/Folder.md)
 - [FreebusyRequest](docs/FreebusyRequest.md)
 - [GetAllCallbackUris200Response](docs/GetAllCallbackUris200Response.md)
 - [GetAllGrants200Response](docs/GetAllGrants200Response.md)
 - [GetAllWorkspaces200Response](docs/GetAllWorkspaces200Response.md)
 - [GetApplication200Response](docs/GetApplication200Response.md)
 - [GetConnectorAll200Response](docs/GetConnectorAll200Response.md)
 - [GetConnectorByProvider200Response](docs/GetConnectorByProvider200Response.md)
 - [GetCredentialAll200Response](docs/GetCredentialAll200Response.md)
 - [GetDomain200Response](docs/GetDomain200Response.md)
 - [GetDomainInfo200Response](docs/GetDomainInfo200Response.md)
 - [GetGrantById200Response](docs/GetGrantById200Response.md)
 - [GetIamCredential200Response](docs/GetIamCredential200Response.md)
 - [GetMessageSendEvents200Response](docs/GetMessageSendEvents200Response.md)
 - [GetMessageTrackingEvents200Response](docs/GetMessageTrackingEvents200Response.md)
 - [GetMockPayloadInput](docs/GetMockPayloadInput.md)
 - [GetSendBreakdown200Response](docs/GetSendBreakdown200Response.md)
 - [GetSendEvent200Response](docs/GetSendEvent200Response.md)
 - [GetSendSummary200Response](docs/GetSendSummary200Response.md)
 - [GetSendTimeseries200Response](docs/GetSendTimeseries200Response.md)
 - [GetTrackingBreakdown200Response](docs/GetTrackingBreakdown200Response.md)
 - [GetTrackingEvent200Response](docs/GetTrackingEvent200Response.md)
 - [GetTrackingSummary200Response](docs/GetTrackingSummary200Response.md)
 - [GetTrackingTimeseries200Response](docs/GetTrackingTimeseries200Response.md)
 - [GoToMeeting](docs/GoToMeeting.md)
 - [GoToMeetingDetails](docs/GoToMeetingDetails.md)
 - [Google](docs/Google.md)
 - [GoogleBulkAuth](docs/GoogleBulkAuth.md)
 - [GoogleBulkAuthSettings](docs/GoogleBulkAuthSettings.md)
 - [GoogleMeet](docs/GoogleMeet.md)
 - [GoogleMeetDetails](docs/GoogleMeetDetails.md)
 - [GoogleSettings](docs/GoogleSettings.md)
 - [GrantObject](docs/GrantObject.md)
 - [GrantRuleEvaluationObject](docs/GrantRuleEvaluationObject.md)
 - [GrantRuleEvaluationObjectAppliedActions](docs/GrantRuleEvaluationObjectAppliedActions.md)
 - [GrantRuleEvaluationObjectEvaluationInput](docs/GrantRuleEvaluationObjectEvaluationInput.md)
 - [GrantSettingsObject](docs/GrantSettingsObject.md)
 - [GroupBooking](docs/GroupBooking.md)
 - [GroupConfiguration](docs/GroupConfiguration.md)
 - [GroupConfiguration1](docs/GroupConfiguration1.md)
 - [GroupConfiguration1AllOfData](docs/GroupConfiguration1AllOfData.md)
 - [GroupConfigurationGroupBooking](docs/GroupConfigurationGroupBooking.md)
 - [GroupConfigurationGroupBookingRemindersInner](docs/GroupConfigurationGroupBookingRemindersInner.md)
 - [GroupConfigurationScheduler](docs/GroupConfigurationScheduler.md)
 - [GroupConfigurationSchedulerEmailTemplate](docs/GroupConfigurationSchedulerEmailTemplate.md)
 - [GroupConfigurationSchedulerEmailTemplateBookingConfirmed](docs/GroupConfigurationSchedulerEmailTemplateBookingConfirmed.md)
 - [GroupConfigurationUpdate](docs/GroupConfigurationUpdate.md)
 - [GroupEventInfo](docs/GroupEventInfo.md)
 - [GroupEventInfoParticipantsInner](docs/GroupEventInfoParticipantsInner.md)
 - [ICSSendError](docs/ICSSendError.md)
 - [ICSSendErrorSendIcsError](docs/ICSSendErrorSendIcsError.md)
 - [ICloud](docs/ICloud.md)
 - [ICloud1](docs/ICloud1.md)
 - [ICloud1Settings](docs/ICloud1Settings.md)
 - [IMAP](docs/IMAP.md)
 - [IMAP1](docs/IMAP1.md)
 - [IMAP1Settings](docs/IMAP1Settings.md)
 - [ImportGroupEventResponse](docs/ImportGroupEventResponse.md)
 - [ImportGroupEventResponseImportFailedInner](docs/ImportGroupEventResponseImportFailedInner.md)
 - [ImportGroupEventsRequestInner](docs/ImportGroupEventsRequestInner.md)
 - [ImportGroupEventsRequestInnerExceptionsInner](docs/ImportGroupEventsRequestInnerExceptionsInner.md)
 - [ImportGroupEventsRequestInnerExceptionsInnerParticipantsInner](docs/ImportGroupEventsRequestInnerExceptionsInnerParticipantsInner.md)
 - [InfoOauth2Token200Response](docs/InfoOauth2Token200Response.md)
 - [InfoOauth2Token200ResponseData](docs/InfoOauth2Token200ResponseData.md)
 - [InfoOauth2Token400Response](docs/InfoOauth2Token400Response.md)
 - [InfoOauth2Token400ResponseError](docs/InfoOauth2Token400ResponseError.md)
 - [InlineObject](docs/InlineObject.md)
 - [InlineObject1](docs/InlineObject1.md)
 - [InlineObject10](docs/InlineObject10.md)
 - [InlineObject10Error](docs/InlineObject10Error.md)
 - [InlineObject11](docs/InlineObject11.md)
 - [InlineObject11Data](docs/InlineObject11Data.md)
 - [InlineObject12](docs/InlineObject12.md)
 - [InlineObject12Error](docs/InlineObject12Error.md)
 - [InlineObject13](docs/InlineObject13.md)
 - [InlineObject14](docs/InlineObject14.md)
 - [InlineObject14Error](docs/InlineObject14Error.md)
 - [InlineObject15](docs/InlineObject15.md)
 - [InlineObject15Data](docs/InlineObject15Data.md)
 - [InlineObject16](docs/InlineObject16.md)
 - [InlineObject16Data](docs/InlineObject16Data.md)
 - [InlineObject17](docs/InlineObject17.md)
 - [InlineObject17Data](docs/InlineObject17Data.md)
 - [InlineObject17DataData](docs/InlineObject17DataData.md)
 - [InlineObject18](docs/InlineObject18.md)
 - [InlineObject19](docs/InlineObject19.md)
 - [InlineObject19DataInner](docs/InlineObject19DataInner.md)
 - [InlineObject1Error](docs/InlineObject1Error.md)
 - [InlineObject2](docs/InlineObject2.md)
 - [InlineObject20](docs/InlineObject20.md)
 - [InlineObject20Error](docs/InlineObject20Error.md)
 - [InlineObject21](docs/InlineObject21.md)
 - [InlineObject21Data](docs/InlineObject21Data.md)
 - [InlineObject22](docs/InlineObject22.md)
 - [InlineObject22Error](docs/InlineObject22Error.md)
 - [InlineObject23](docs/InlineObject23.md)
 - [InlineObject23Data](docs/InlineObject23Data.md)
 - [InlineObject24](docs/InlineObject24.md)
 - [InlineObject24Data](docs/InlineObject24Data.md)
 - [InlineObject25](docs/InlineObject25.md)
 - [InlineObject25Error](docs/InlineObject25Error.md)
 - [InlineObject26](docs/InlineObject26.md)
 - [InlineObject26DataInner](docs/InlineObject26DataInner.md)
 - [InlineObject27](docs/InlineObject27.md)
 - [InlineObject27Data](docs/InlineObject27Data.md)
 - [InlineObject28](docs/InlineObject28.md)
 - [InlineObject28Data](docs/InlineObject28Data.md)
 - [InlineObject29](docs/InlineObject29.md)
 - [InlineObject29Data](docs/InlineObject29Data.md)
 - [InlineObject3](docs/InlineObject3.md)
 - [InlineObject30](docs/InlineObject30.md)
 - [InlineObject30Error](docs/InlineObject30Error.md)
 - [InlineObject31](docs/InlineObject31.md)
 - [InlineObject32](docs/InlineObject32.md)
 - [InlineObject33](docs/InlineObject33.md)
 - [InlineObject33DataInner](docs/InlineObject33DataInner.md)
 - [InlineObject34](docs/InlineObject34.md)
 - [InlineObject35](docs/InlineObject35.md)
 - [InlineObject36](docs/InlineObject36.md)
 - [InlineObject36Data](docs/InlineObject36Data.md)
 - [InlineObject37](docs/InlineObject37.md)
 - [InlineObject38](docs/InlineObject38.md)
 - [InlineObject39](docs/InlineObject39.md)
 - [InlineObject4](docs/InlineObject4.md)
 - [InlineObject40](docs/InlineObject40.md)
 - [InlineObject41](docs/InlineObject41.md)
 - [InlineObject42](docs/InlineObject42.md)
 - [InlineObject43](docs/InlineObject43.md)
 - [InlineObject44](docs/InlineObject44.md)
 - [InlineObject45](docs/InlineObject45.md)
 - [InlineObject46](docs/InlineObject46.md)
 - [InlineObject47](docs/InlineObject47.md)
 - [InlineObject48](docs/InlineObject48.md)
 - [InlineObject49](docs/InlineObject49.md)
 - [InlineObject5](docs/InlineObject5.md)
 - [InlineObject50](docs/InlineObject50.md)
 - [InlineObject51](docs/InlineObject51.md)
 - [InlineObject51AllOfData](docs/InlineObject51AllOfData.md)
 - [InlineObject52](docs/InlineObject52.md)
 - [InlineObject52DataInner](docs/InlineObject52DataInner.md)
 - [InlineObject52DataInnerTimeSlotsInner](docs/InlineObject52DataInnerTimeSlotsInner.md)
 - [InlineObject53](docs/InlineObject53.md)
 - [InlineObject54](docs/InlineObject54.md)
 - [InlineObject55](docs/InlineObject55.md)
 - [InlineObject56](docs/InlineObject56.md)
 - [InlineObject56AllOfData](docs/InlineObject56AllOfData.md)
 - [InlineObject57](docs/InlineObject57.md)
 - [InlineObject58](docs/InlineObject58.md)
 - [InlineObject59](docs/InlineObject59.md)
 - [InlineObject5DataInner](docs/InlineObject5DataInner.md)
 - [InlineObject6](docs/InlineObject6.md)
 - [InlineObject60](docs/InlineObject60.md)
 - [InlineObject61](docs/InlineObject61.md)
 - [InlineObject62](docs/InlineObject62.md)
 - [InlineObject63](docs/InlineObject63.md)
 - [InlineObject64](docs/InlineObject64.md)
 - [InlineObject65](docs/InlineObject65.md)
 - [InlineObject65AllOfData](docs/InlineObject65AllOfData.md)
 - [InlineObject66](docs/InlineObject66.md)
 - [InlineObject66AllOfData](docs/InlineObject66AllOfData.md)
 - [InlineObject67](docs/InlineObject67.md)
 - [InlineObject68](docs/InlineObject68.md)
 - [InlineObject68AllOfData](docs/InlineObject68AllOfData.md)
 - [InlineObject68AllOfDataAllOfErrorsInner](docs/InlineObject68AllOfDataAllOfErrorsInner.md)
 - [InlineObject69](docs/InlineObject69.md)
 - [InlineObject6AllOfData](docs/InlineObject6AllOfData.md)
 - [InlineObject7](docs/InlineObject7.md)
 - [InlineObject70](docs/InlineObject70.md)
 - [InlineObject71](docs/InlineObject71.md)
 - [InlineObject71AllOfData](docs/InlineObject71AllOfData.md)
 - [InlineObject72](docs/InlineObject72.md)
 - [InlineObject73](docs/InlineObject73.md)
 - [InlineObject74](docs/InlineObject74.md)
 - [InlineObject74AllOfData](docs/InlineObject74AllOfData.md)
 - [InlineObject74AllOfDataAllOfHistoryInner](docs/InlineObject74AllOfDataAllOfHistoryInner.md)
 - [InlineObject75](docs/InlineObject75.md)
 - [InlineObject75Data](docs/InlineObject75Data.md)
 - [InlineObject76](docs/InlineObject76.md)
 - [InlineObject77](docs/InlineObject77.md)
 - [InlineObject77Error](docs/InlineObject77Error.md)
 - [InlineObject78](docs/InlineObject78.md)
 - [InlineObject79](docs/InlineObject79.md)
 - [InlineObject79Error](docs/InlineObject79Error.md)
 - [InlineObject7DataInner](docs/InlineObject7DataInner.md)
 - [InlineObject8](docs/InlineObject8.md)
 - [InlineObject80](docs/InlineObject80.md)
 - [InlineObject80Data](docs/InlineObject80Data.md)
 - [InlineObject81](docs/InlineObject81.md)
 - [InlineObject81Data](docs/InlineObject81Data.md)
 - [InlineObject82](docs/InlineObject82.md)
 - [InlineObject82Error](docs/InlineObject82Error.md)
 - [InlineObject83](docs/InlineObject83.md)
 - [InlineObject84](docs/InlineObject84.md)
 - [InlineObject84Error](docs/InlineObject84Error.md)
 - [InlineObject85](docs/InlineObject85.md)
 - [InlineObject86](docs/InlineObject86.md)
 - [InlineObject86Error](docs/InlineObject86Error.md)
 - [InlineObject87](docs/InlineObject87.md)
 - [InlineObject87AllOfDataInner](docs/InlineObject87AllOfDataInner.md)
 - [InlineObject88](docs/InlineObject88.md)
 - [InlineObject89](docs/InlineObject89.md)
 - [InlineObject89DataInner](docs/InlineObject89DataInner.md)
 - [InlineObject89DataInnerEvent](docs/InlineObject89DataInnerEvent.md)
 - [InlineObject8Error](docs/InlineObject8Error.md)
 - [InlineObject9](docs/InlineObject9.md)
 - [InlineObject90](docs/InlineObject90.md)
 - [InlineObject91](docs/InlineObject91.md)
 - [InlineObject92](docs/InlineObject92.md)
 - [InlineObject93](docs/InlineObject93.md)
 - [InlineObject93AllOfData](docs/InlineObject93AllOfData.md)
 - [InlineObject94](docs/InlineObject94.md)
 - [InlineObject95](docs/InlineObject95.md)
 - [InlineObject96](docs/InlineObject96.md)
 - [InlineObject97](docs/InlineObject97.md)
 - [InlineObject98](docs/InlineObject98.md)
 - [InlineObject98AllOfData](docs/InlineObject98AllOfData.md)
 - [InlineObject9Error](docs/InlineObject9Error.md)
 - [IosCallbackwSettings](docs/IosCallbackwSettings.md)
 - [IosCallbackwSettingsSettings](docs/IosCallbackwSettingsSettings.md)
 - [JsCallbackwSettings](docs/JsCallbackwSettings.md)
 - [JsCallbackwSettingsSettings](docs/JsCallbackwSettingsSettings.md)
 - [ListDomains200Response](docs/ListDomains200Response.md)
 - [ListIamCredentials200Response](docs/ListIamCredentials200Response.md)
 - [ListIamPrincipals200Response](docs/ListIamPrincipals200Response.md)
 - [ListItemObject](docs/ListItemObject.md)
 - [ListListItems200Response](docs/ListListItems200Response.md)
 - [ListLists200Response](docs/ListLists200Response.md)
 - [ListObject](docs/ListObject.md)
 - [ListPolicies200Response](docs/ListPolicies200Response.md)
 - [ListRuleEvaluations200Response](docs/ListRuleEvaluations200Response.md)
 - [ListRules200Response](docs/ListRules200Response.md)
 - [ListRules200ResponseData](docs/ListRules200ResponseData.md)
 - [ListSendAlertRules200Response](docs/ListSendAlertRules200Response.md)
 - [ListSendEvents200Response](docs/ListSendEvents200Response.md)
 - [ListTrackingEvents200Response](docs/ListTrackingEvents200Response.md)
 - [LocationInner](docs/LocationInner.md)
 - [ManuallyAssignWorkspace200Response](docs/ManuallyAssignWorkspace200Response.md)
 - [ManuallyAssignWorkspace200ResponseData](docs/ManuallyAssignWorkspace200ResponseData.md)
 - [ManuallyAssignWorkspaceRequest](docs/ManuallyAssignWorkspaceRequest.md)
 - [MeetingSettings](docs/MeetingSettings.md)
 - [MeetingSettingsAllOfTranscriptionSettings](docs/MeetingSettingsAllOfTranscriptionSettings.md)
 - [MeetingSettingsCommon](docs/MeetingSettingsCommon.md)
 - [MeetingSettingsCommonActionItemsSettings](docs/MeetingSettingsCommonActionItemsSettings.md)
 - [MeetingSettingsCommonSummarySettings](docs/MeetingSettingsCommonSummarySettings.md)
 - [Message](docs/Message.md)
 - [MessageHeader](docs/MessageHeader.md)
 - [MessageJunkReason](docs/MessageJunkReason.md)
 - [MessageJunkReasonSpamDetection](docs/MessageJunkReasonSpamDetection.md)
 - [MessageJunkReasonSpamDetectionSymbolsInner](docs/MessageJunkReasonSpamDetectionSymbolsInner.md)
 - [MessageParticipant](docs/MessageParticipant.md)
 - [MessageParticipantResponse](docs/MessageParticipantResponse.md)
 - [MessageSendResponse](docs/MessageSendResponse.md)
 - [MessageTrackingOptions](docs/MessageTrackingOptions.md)
 - [MessageUpdatePayload](docs/MessageUpdatePayload.md)
 - [Messages](docs/Messages.md)
 - [Microsoft](docs/Microsoft.md)
 - [MicrosoftBulkAuth](docs/MicrosoftBulkAuth.md)
 - [MicrosoftBulkAuthSettings](docs/MicrosoftBulkAuthSettings.md)
 - [MicrosoftSettings](docs/MicrosoftSettings.md)
 - [MicrosoftTeams](docs/MicrosoftTeams.md)
 - [MicrosoftTeamsDetails](docs/MicrosoftTeamsDetails.md)
 - [MigrationGetJobs200Response](docs/MigrationGetJobs200Response.md)
 - [MigrationImportV2App200Response](docs/MigrationImportV2App200Response.md)
 - [MigrationJob](docs/MigrationJob.md)
 - [MigrationLinkV2v3Apps200Response](docs/MigrationLinkV2v3Apps200Response.md)
 - [MigrationSnapshotBatchClone200Response](docs/MigrationSnapshotBatchClone200Response.md)
 - [MigrationSnapshotBatchClone200ResponseData](docs/MigrationSnapshotBatchClone200ResponseData.md)
 - [MigrationSnapshotBatchCloneRequest](docs/MigrationSnapshotBatchCloneRequest.md)
 - [Model400](docs/Model400.md)
 - [Model400Error](docs/Model400Error.md)
 - [Model401](docs/Model401.md)
 - [Model401Error](docs/Model401Error.md)
 - [Model403](docs/Model403.md)
 - [Model403Error](docs/Model403Error.md)
 - [Model404](docs/Model404.md)
 - [Model404Error](docs/Model404Error.md)
 - [Notetaker](docs/Notetaker.md)
 - [NotetakerHistoryEvent](docs/NotetakerHistoryEvent.md)
 - [NotetakerHistoryEventData](docs/NotetakerHistoryEventData.md)
 - [NotetakerHistoryEventDataEvent](docs/NotetakerHistoryEventDataEvent.md)
 - [NotetakerHistoryEventDataMedia](docs/NotetakerHistoryEventDataMedia.md)
 - [NotetakerMedia](docs/NotetakerMedia.md)
 - [NotetakerMediaActionItems](docs/NotetakerMediaActionItems.md)
 - [NotetakerMediaRecording](docs/NotetakerMediaRecording.md)
 - [NotetakerMediaSummary](docs/NotetakerMediaSummary.md)
 - [NotetakerMediaThumbnail](docs/NotetakerMediaThumbnail.md)
 - [NotetakerMediaTranscript](docs/NotetakerMediaTranscript.md)
 - [NotetakerSettings](docs/NotetakerSettings.md)
 - [NotetakerSettingsActionItemsSettings](docs/NotetakerSettingsActionItemsSettings.md)
 - [NotetakerSettingsSummarySettings](docs/NotetakerSettingsSummarySettings.md)
 - [NotetakerSettingsTranscriptionSettings](docs/NotetakerSettingsTranscriptionSettings.md)
 - [Notetakers](docs/Notetakers.md)
 - [NylasAgentAccount](docs/NylasAgentAccount.md)
 - [NylasAgentAccount1](docs/NylasAgentAccount1.md)
 - [NylasAgentAccount1Settings](docs/NylasAgentAccount1Settings.md)
 - [OnJoinMessage](docs/OnJoinMessage.md)
 - [OnParticipantJoinMessage](docs/OnParticipantJoinMessage.md)
 - [Organizer](docs/Organizer.md)
 - [OverridesInner](docs/OverridesInner.md)
 - [PatchBookingsIdRequest](docs/PatchBookingsIdRequest.md)
 - [PatchCredentialByIdRequest](docs/PatchCredentialByIdRequest.md)
 - [PatchGrantByIdRequest](docs/PatchGrantByIdRequest.md)
 - [PolicyObject](docs/PolicyObject.md)
 - [PolicyObjectLimits](docs/PolicyObjectLimits.md)
 - [PolicyObjectSpamDetection](docs/PolicyObjectSpamDetection.md)
 - [PostAvailabilityRequest](docs/PostAvailabilityRequest.md)
 - [PostAvailabilityRequestParticipantsInner](docs/PostAvailabilityRequestParticipantsInner.md)
 - [PostConfigurationsRequest](docs/PostConfigurationsRequest.md)
 - [PostContactRequest](docs/PostContactRequest.md)
 - [PostDraftRequestDraft](docs/PostDraftRequestDraft.md)
 - [PostSessionsRequest](docs/PostSessionsRequest.md)
 - [PostSignatureRequest](docs/PostSignatureRequest.md)
 - [Principal](docs/Principal.md)
 - [PrincipalCreate](docs/PrincipalCreate.md)
 - [PrincipalUpdate](docs/PrincipalUpdate.md)
 - [PropertiesNotetakerSettings](docs/PropertiesNotetakerSettings.md)
 - [PubsubInputPayload](docs/PubsubInputPayload.md)
 - [PutCalendarsIdRequest](docs/PutCalendarsIdRequest.md)
 - [PutConfigurationsIdRequest](docs/PutConfigurationsIdRequest.md)
 - [PutContactRequest](docs/PutContactRequest.md)
 - [PutDraftsIdRequestDraft](docs/PutDraftsIdRequestDraft.md)
 - [PutGrantSettingRequest](docs/PutGrantSettingRequest.md)
 - [PutGroupEventRequest](docs/PutGroupEventRequest.md)
 - [PutGroupEventRequestConferencing](docs/PutGroupEventRequestConferencing.md)
 - [PutPubsubByIdRequest](docs/PutPubsubByIdRequest.md)
 - [PutSignatureRequest](docs/PutSignatureRequest.md)
 - [PutSnsByIdRequest](docs/PutSnsByIdRequest.md)
 - [RateStatus](docs/RateStatus.md)
 - [RateTile](docs/RateTile.md)
 - [RedirectURIObject](docs/RedirectURIObject.md)
 - [RefreshAccessToken](docs/RefreshAccessToken.md)
 - [RefreshToken](docs/RefreshToken.md)
 - [RefreshTokenSettings](docs/RefreshTokenSettings.md)
 - [RemoveListItemsRequest](docs/RemoveListItemsRequest.md)
 - [RenderAppLevelTemplateRequest](docs/RenderAppLevelTemplateRequest.md)
 - [RenderTemplateHtmlRequest](docs/RenderTemplateHtmlRequest.md)
 - [Resource](docs/Resource.md)
 - [ResourceBinding](docs/ResourceBinding.md)
 - [RuleObject](docs/RuleObject.md)
 - [RuleObjectActionsInner](docs/RuleObjectActionsInner.md)
 - [RuleObjectMatch](docs/RuleObjectMatch.md)
 - [RuleObjectMatchConditionsInner](docs/RuleObjectMatchConditionsInner.md)
 - [RuleObjectMatchConditionsInnerValue](docs/RuleObjectMatchConditionsInnerValue.md)
 - [Schedules](docs/Schedules.md)
 - [SchedulesStatus](docs/SchedulesStatus.md)
 - [SendBreakdown](docs/SendBreakdown.md)
 - [SendBreakdownRowsInner](docs/SendBreakdownRowsInner.md)
 - [SendEvent](docs/SendEvent.md)
 - [SendFinding](docs/SendFinding.md)
 - [SendFindingEvidence](docs/SendFindingEvidence.md)
 - [SendMessage](docs/SendMessage.md)
 - [SendMessageMessage](docs/SendMessageMessage.md)
 - [SendMessageRecipientsInner](docs/SendMessageRecipientsInner.md)
 - [SendMessageRecipientsInnerEventsInner](docs/SendMessageRecipientsInnerEventsInner.md)
 - [SendMessageRequest](docs/SendMessageRequest.md)
 - [SendMessageRequest1Message](docs/SendMessageRequest1Message.md)
 - [SendMessageRequestAttachmentsInner](docs/SendMessageRequestAttachmentsInner.md)
 - [SendMessageRequestBccInner](docs/SendMessageRequestBccInner.md)
 - [SendMessageRequestCcInner](docs/SendMessageRequestCcInner.md)
 - [SendMessageRequestCustomHeadersInner](docs/SendMessageRequestCustomHeadersInner.md)
 - [SendMessageRequestFromInner](docs/SendMessageRequestFromInner.md)
 - [SendMessageRequestReplyToInner](docs/SendMessageRequestReplyToInner.md)
 - [SendMessageRequestTemplate](docs/SendMessageRequestTemplate.md)
 - [SendMessageRequestToInner](docs/SendMessageRequestToInner.md)
 - [SendMessageRequestTrackingOptions](docs/SendMessageRequestTrackingOptions.md)
 - [SendSummary](docs/SendSummary.md)
 - [SendSummaryHealth](docs/SendSummaryHealth.md)
 - [SendSummaryMetrics](docs/SendSummaryMetrics.md)
 - [SendSummaryMetricsBounceRate](docs/SendSummaryMetricsBounceRate.md)
 - [SendSummaryMetricsComplaintRate](docs/SendSummaryMetricsComplaintRate.md)
 - [SendSummaryMetricsDeliveryRate](docs/SendSummaryMetricsDeliveryRate.md)
 - [SendTestEventInput](docs/SendTestEventInput.md)
 - [SendTimeseries](docs/SendTimeseries.md)
 - [SendTimeseriesBucketsInner](docs/SendTimeseriesBucketsInner.md)
 - [SendTransactionalEmail200Response](docs/SendTransactionalEmail200Response.md)
 - [SendTransactionalEmailRequest](docs/SendTransactionalEmailRequest.md)
 - [SendTransactionalEmailRequest1Message](docs/SendTransactionalEmailRequest1Message.md)
 - [SendTransactionalEmailRequestBccInner](docs/SendTransactionalEmailRequestBccInner.md)
 - [SendTransactionalEmailRequestFrom](docs/SendTransactionalEmailRequestFrom.md)
 - [SendTransactionalEmailRequestTemplate](docs/SendTransactionalEmailRequestTemplate.md)
 - [SendTransactionalEmailRequestTrackingOptions](docs/SendTransactionalEmailRequestTrackingOptions.md)
 - [ServiceAccount](docs/ServiceAccount.md)
 - [Signature](docs/Signature.md)
 - [SkypeForBusiness](docs/SkypeForBusiness.md)
 - [SkypeForBusinessDetails](docs/SkypeForBusinessDetails.md)
 - [SkypeForConsumer](docs/SkypeForConsumer.md)
 - [SkypeForConsumerDetails](docs/SkypeForConsumerDetails.md)
 - [SmartCompose](docs/SmartCompose.md)
 - [SmartComposeSuggestion](docs/SmartComposeSuggestion.md)
 - [StandaloneNotetaker](docs/StandaloneNotetaker.md)
 - [StandaloneNotetakerHistoryEvent](docs/StandaloneNotetakerHistoryEvent.md)
 - [StandaloneNotetakerHistoryEventData](docs/StandaloneNotetakerHistoryEventData.md)
 - [StandardConfiguration](docs/StandardConfiguration.md)
 - [StandardConfiguration1](docs/StandardConfiguration1.md)
 - [StandardConfiguration1AllOfData](docs/StandardConfiguration1AllOfData.md)
 - [StandardConfigurationAvailability](docs/StandardConfigurationAvailability.md)
 - [StandardConfigurationAvailabilityAvailabilityRules](docs/StandardConfigurationAvailabilityAvailabilityRules.md)
 - [StandardConfigurationAvailabilityAvailabilityRulesBuffer](docs/StandardConfigurationAvailabilityAvailabilityRulesBuffer.md)
 - [StandardConfigurationEventBooking](docs/StandardConfigurationEventBooking.md)
 - [StandardConfigurationEventBookingRemindersInner](docs/StandardConfigurationEventBookingRemindersInner.md)
 - [StandardConfigurationParticipantsInner](docs/StandardConfigurationParticipantsInner.md)
 - [StandardConfigurationParticipantsInnerAvailability](docs/StandardConfigurationParticipantsInnerAvailability.md)
 - [StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner](docs/StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner.md)
 - [StandardConfigurationParticipantsInnerBooking](docs/StandardConfigurationParticipantsInnerBooking.md)
 - [StandardConfigurationScheduler](docs/StandardConfigurationScheduler.md)
 - [StandardConfigurationSchedulerAdditionalFields](docs/StandardConfigurationSchedulerAdditionalFields.md)
 - [StandardConfigurationSchedulerAdditionalFieldsExampleField](docs/StandardConfigurationSchedulerAdditionalFieldsExampleField.md)
 - [StandardConfigurationSchedulerEmailTemplate](docs/StandardConfigurationSchedulerEmailTemplate.md)
 - [StandardConfigurationSchedulerEmailTemplateBookingConfirmed](docs/StandardConfigurationSchedulerEmailTemplateBookingConfirmed.md)
 - [TeamsForBusiness](docs/TeamsForBusiness.md)
 - [TeamsForBusinessDetails](docs/TeamsForBusinessDetails.md)
 - [Template](docs/Template.md)
 - [Thread](docs/Thread.md)
 - [ThreadParticipantsInner](docs/ThreadParticipantsInner.md)
 - [TimeSlot](docs/TimeSlot.md)
 - [TrackingBreakdown](docs/TrackingBreakdown.md)
 - [TrackingBreakdownRowsInner](docs/TrackingBreakdownRowsInner.md)
 - [TrackingEvent](docs/TrackingEvent.md)
 - [TrackingMessage](docs/TrackingMessage.md)
 - [TrackingMessageClicks](docs/TrackingMessageClicks.md)
 - [TrackingMessageClicksLinksInner](docs/TrackingMessageClicksLinksInner.md)
 - [TrackingMessageEventsInner](docs/TrackingMessageEventsInner.md)
 - [TrackingMessageOpens](docs/TrackingMessageOpens.md)
 - [TrackingMessageTracking](docs/TrackingMessageTracking.md)
 - [TrackingSummary](docs/TrackingSummary.md)
 - [TrackingSummaryMetrics](docs/TrackingSummaryMetrics.md)
 - [TrackingTimeseries](docs/TrackingTimeseries.md)
 - [TrackingTimeseriesBucketsInner](docs/TrackingTimeseriesBucketsInner.md)
 - [TransactionalSendMessage](docs/TransactionalSendMessage.md)
 - [TransactionalSendMessageTemplate](docs/TransactionalSendMessageTemplate.md)
 - [TransactionalSendMessageTrackingOptions](docs/TransactionalSendMessageTrackingOptions.md)
 - [TranslateV2idToProviderId200Response](docs/TranslateV2idToProviderId200Response.md)
 - [TranslateV2idToProviderIdRequest](docs/TranslateV2idToProviderIdRequest.md)
 - [TranslateV2v3Id](docs/TranslateV2v3Id.md)
 - [TranslateV2v3IdTranslationsInner](docs/TranslateV2v3IdTranslationsInner.md)
 - [UpdateAppLevelTemplateRequest](docs/UpdateAppLevelTemplateRequest.md)
 - [UpdateConnectorByProviderRequest](docs/UpdateConnectorByProviderRequest.md)
 - [UpdateDomain200Response](docs/UpdateDomain200Response.md)
 - [UpdateDomain200ResponseData](docs/UpdateDomain200ResponseData.md)
 - [UpdateDomainRequest](docs/UpdateDomainRequest.md)
 - [UpdateFolder](docs/UpdateFolder.md)
 - [UpdateListRequest](docs/UpdateListRequest.md)
 - [UpdateNotetakerConfigRequest](docs/UpdateNotetakerConfigRequest.md)
 - [UpdateNotetakerRequest](docs/UpdateNotetakerRequest.md)
 - [UpdatePolicyRequest](docs/UpdatePolicyRequest.md)
 - [UpdatePolicyRequestLimits](docs/UpdatePolicyRequestLimits.md)
 - [UpdatePolicyRequestSpamDetection](docs/UpdatePolicyRequestSpamDetection.md)
 - [UpdateRuleRequest](docs/UpdateRuleRequest.md)
 - [UpdateRuleRequestActionsInner](docs/UpdateRuleRequestActionsInner.md)
 - [UpdateRuleRequestMatch](docs/UpdateRuleRequestMatch.md)
 - [UpdateRuleRequestMatchConditionsInner](docs/UpdateRuleRequestMatchConditionsInner.md)
 - [UpdateRuleRequestMatchConditionsInnerValue](docs/UpdateRuleRequestMatchConditionsInnerValue.md)
 - [UpdateThreadPayload](docs/UpdateThreadPayload.md)
 - [UpdateWorkflowRequest](docs/UpdateWorkflowRequest.md)
 - [UpdateWorkspaceRequest](docs/UpdateWorkspaceRequest.md)
 - [ValidateTimeSlotRequest](docs/ValidateTimeSlotRequest.md)
 - [VerifyDomain200Response](docs/VerifyDomain200Response.md)
 - [VideoOutput](docs/VideoOutput.md)
 - [VirtualCalendar](docs/VirtualCalendar.md)
 - [VirtualCalendarSettings](docs/VirtualCalendarSettings.md)
 - [VirtualCalendars](docs/VirtualCalendars.md)
 - [WebDesktopCallbackNoSettings](docs/WebDesktopCallbackNoSettings.md)
 - [WebEx](docs/WebEx.md)
 - [WebExDetails](docs/WebExDetails.md)
 - [Window](docs/Window.md)
 - [Workflow](docs/Workflow.md)
 - [WorkflowFrom](docs/WorkflowFrom.md)
 - [WorkspaceObject](docs/WorkspaceObject.md)
 - [Yahoo](docs/Yahoo.md)
 - [YahooSettings](docs/YahooSettings.md)
 - [Zoom](docs/Zoom.md)
 - [ZoomMeeting](docs/ZoomMeeting.md)
 - [ZoomMeetingDetails](docs/ZoomMeetingDetails.md)
 - [ZoomMeetings](docs/ZoomMeetings.md)
 - [ZoomMeetingsSettings](docs/ZoomMeetingsSettings.md)
 - [ZoomSettings](docs/ZoomSettings.md)


<a id="documentation-for-authorization"></a>
## Documentation For Authorization


Authentication schemes defined for the API:
<a id="IAM_API_KEY"></a>
### IAM_API_KEY

- **Type**: Bearer authentication (IAM API key)

<a id="ACCESS_TOKEN"></a>
### ACCESS_TOKEN

- **Type**: Bearer authentication (NYLAS_ACCESS_TOKEN)

<a id="NYLAS_API_KEY"></a>
### NYLAS_API_KEY

- **Type**: Bearer authentication (NYLAS_API_KEY)

<a id="SCHEDULER_SESSION_TOKEN"></a>
### SCHEDULER_SESSION_TOKEN

- **Type**: Bearer authentication (Session ID)


## Author




## Request headers

Header names are compared case-insensitively in all Python client libraries.
Request headers are copied; supplying `_headers` does not change the caller's dict
or the client's shared defaults. The public `_headers` argument retains its dict
validation and existing value serialization. Pydantic can coerce mappings such as HTTPX `Headers` to a dict,
combining repeated fields into a single value; `_headers` does not provide a
repeated-field or list-of-pairs API.

Precedence, from lowest to highest:

1. `_headers` (within one dict, the last inserted case variant wins).
2. Explicit OpenAPI header parameters and generated `Content-Type` (or `_content_type`).
   Generated `Accept` is added only when neither `_headers` nor explicit header
   parameters contain an `Accept` case variant.
3. `ApiClient.default_headers` (including headers set with `set_default_header`).
4. The client's `cookie` setting, for `Cookie`.
5. Authentication headers. A non-empty `_request_auth` replaces configured
   authentication for that call; `{}` retains configured authentication. Cookie
   authentication appends to the selected `Cookie` value.

This retains the existing precedence for identically spelled names and extends it
to case variants. To override a generated content type, use `_content_type`;
client defaults still take precedence over it. The winning header's spelling and
value are retained for replacements. Cookie authentication uses the canonical
`Cookie` spelling and appends its value. Values containing legitimate
comma-separated lists are not split or deduplicated. This does not remove
duplicate values inside a header or change the handling of repeated fields
supplied directly to the transport.
