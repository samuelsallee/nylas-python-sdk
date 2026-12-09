# coding: utf-8

# flake8: noqa

"""
    Nylas API

    The Nylas API is designed using the [REST](https://en.wikipedia.org/wiki/Representational_State_Transfer) ideology to provide simple and predictable URIs to access and modify objects. Requests support [standard HTTP methods](https://www.w3.org/Protocols/rfc2616/rfc2616-sec9.html) like `GET`, `PUT`, `POST`, and `DELETE`, and [standard status codes](https://www.w3.org/Protocols/rfc2616/rfc2616-sec10.html). Response bodies are always UTF-8 encoded JSON objects, unless explicitly documented otherwise.  You can use the [Nylas Postman collection](https://www.postman.com/trynylas/workspace/nylas-api/overview) to quickly start using the Nylas APIs. For more information, check out the [Nylas Postman collection documentation](/docs/v3/api-references/postman/).  [<img src=\"https://run.pstmn.io/button.svg\" alt=\"Run In Postman\" style=\"width: 128px; height: 32px;\">](https://god.gw.postman.com/run-collection/21157315-b864762a-ddbb-4e08-bcc5-e87bb51a825a?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D21157315-b864762a-ddbb-4e08-bcc5-e87bb51a825a%26entityType%3Dcollection%26workspaceId%3De36cf1fc-a749-494d-9c8c-f3c28f18c342#?env%5Bv3%20Environment%5D=W3sia2V5IjoiYmFzZVVybCIsInZhbHVlIjoiaHR0cHM6Ly9hcGkudXMubnlsYXMuY29tIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik55bGFzIEFQSSBiYXNlIFVSTC4gVXNlIGh0dHBzOi8vYXBpLmV1Lm55bGFzLmNvbSBmb3IgdGhlIEVVIHJlZ2lvbi4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImJlYXJlclRva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJZb3VyIE55bGFzIEFQSSBrZXkgZnJvbSB0aGUgRGFzaGJvYXJkIChodHRwczovL2Rhc2hib2FyZC5ueWxhcy5jb20pLiBVc2VkIGZvciBhbGwgYXV0aGVudGljYXRlZCByZXF1ZXN0cy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImdyYW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiVGhlIGdyYW50IElEIHJlcHJlc2VudGluZyBhbiBlbmQgdXNlcidzIGNvbm5lY3RlZCBhY2NvdW50LiBSZXF1aXJlZCBmb3IgRUNDICYgU2NoZWR1bGVyIGNvbGxlY3Rpb25zLiBGaW5kIHRoaXMgaW4gdGhlIERhc2hib2FyZCB1bmRlciBHcmFudHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhY2Nlc3NfdG9rZW4iLCJ2YWx1ZSI6IiIsInR5cGUiOiJzZWNyZXQiLCJkZXNjcmlwdGlvbiI6IkEgdXNlci1sZXZlbCBhY2Nlc3MgdG9rZW4gcmV0dXJuZWQgZnJvbSB0aGUgT0F1dGggZmxvdy4gQWx0ZXJuYXRpdmUgdG8gdXNpbmcgQVBJIGtleSArIGdyYW50X2lkIGZvciBwZXItdXNlciBhdXRoLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBwbGljYXRpb25faWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJZb3VyIE55bGFzIGFwcGxpY2F0aW9uIElELiBBdXRvLXNldCBieSB0aGUgJ1ZlcmlmeSBBUEkga2V5JyByZXF1ZXN0IGluIHRoZSBBZG1pbiBjb2xsZWN0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoicHJvdmlkZXIiLCJ2YWx1ZSI6Imdvb2dsZSIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJBdXRoIHByb3ZpZGVyIGZvciBjb25uZWN0b3Igb3BlcmF0aW9uczogZ29vZ2xlLCBtaWNyb3NvZnQsIGltYXAsIG9yIHZpcnR1YWwtY2FsZW5kYXIuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJjYWxsYmFja19pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlJlZGlyZWN0IFVSSSBJRC4gU2V0IGFmdGVyIGNyZWF0aW5nIGEgY2FsbGJhY2sgVVJJIGluIHRoZSBBZG1pbiBjb2xsZWN0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY3JlZGVudGlhbF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkNvbm5lY3RvciBjcmVkZW50aWFsIElEIGZvciBzZXJ2aWNlIGFjY291bnRzIG9yIGFwcCBwYXNzd29yZHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3ZWJob29rX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiV2ViaG9vayBkZXN0aW5hdGlvbiBJRC4gU2V0IGFmdGVyIGNyZWF0aW5nIGEgd2ViaG9vay4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNoYW5uZWxfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJQdWIvU3ViIGNoYW5uZWwgSUQuIFNldCBhZnRlciBjcmVhdGluZyBhIGNoYW5uZWwuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3b3Jrc3BhY2VfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJXb3Jrc3BhY2UgSUQgZm9yIGdyYW50IGdyb3VwaW5nICYgb3JnYW5pemF0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBpX2tleV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkFQSSBrZXkgcmVzb3VyY2UgSUQgKG5vdCB0aGUga2V5IGl0c2VsZikuIFVzZWQgZm9yIG1hbmFnaW5nIEFQSSBrZXlzIHZpYSB0aGUgQWRtaW4gQVBJLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibnlsYXNfY2xpZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiWW91ciBOeWxhcyBhcHBsaWNhdGlvbidzIGNsaWVudCBJRC4gVXNlZCBpbiBob3N0ZWQgT0F1dGggYXV0aG9yaXphdGlvbiBVUkxzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibnlsYXNfY2xpZW50X3NlY3JldCIsInZhbHVlIjoiIiwidHlwZSI6InNlY3JldCIsImRlc2NyaXB0aW9uIjoiWW91ciBOeWxhcyBhcHBsaWNhdGlvbidzIGNsaWVudCBzZWNyZXQuIFVzZWQgaW4gdGhlIE9BdXRoIHRva2VuIGV4Y2hhbmdlIHN0ZXAuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJyZWRpcmVjdF91cmkiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJPQXV0aCBjYWxsYmFjayBVUkwgcmVnaXN0ZXJlZCB3aXRoIHlvdXIgTnlsYXMgYXBwbGljYXRpb24uIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJyZXNwb25zZV90eXBlIiwidmFsdWUiOiJjb2RlIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik9BdXRoIHJlc3BvbnNlIHR5cGUuIFVzZSAnY29kZScgZm9yIHNlcnZlci1zaWRlIGF1dGggKHJlY29tbWVuZGVkKSBvciAndG9rZW4nIGZvciBjbGllbnQtc2lkZS4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNvZGUiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJBdXRob3JpemF0aW9uIGNvZGUgcmV0dXJuZWQgZnJvbSBob3N0ZWQgT0F1dGguIFVzZWQgdG8gZXhjaGFuZ2UgZm9yIGFuIGFjY2VzcyB0b2tlbi4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImlkX3Rva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiSUQgdG9rZW4gZm9yIGN1c3RvbSBhdXRoZW50aWNhdGlvbiBmbG93cy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImVtYWlsIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRW1haWwgYWRkcmVzcyB1c2VkIGFzIGxvZ2luX2hpbnQgaW4gT0F1dGggZmxvd3MuIFByZS1maWxscyB0aGUgcHJvdmlkZXIgc2lnbi1pbiBwYWdlLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZ29vZ2xlX2NsaWVudF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IllvdXIgR29vZ2xlIE9BdXRoIGNsaWVudCBJRC4gVXNlZCB3aGVuIGNyZWF0aW5nIGEgR29vZ2xlIGNvbm5lY3Rvci4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6Imdvb2dsZV9jbGllbnRfc2VjcmV0IiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJZb3VyIEdvb2dsZSBPQXV0aCBjbGllbnQgc2VjcmV0LiBVc2VkIHdoZW4gY3JlYXRpbmcgYSBHb29nbGUgY29ubmVjdG9yLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY2FsZW5kYXJfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJDYWxlbmRhciBJRC4gQ2FuIGJlIHRoZSBncmFudCdzIGVtYWlsIGFkZHJlc3Mgb3IgJ3ByaW1hcnknIGZvciB0aGUgZGVmYXVsdCBjYWxlbmRhci4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImV2ZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRXZlbnQgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGNyZWF0aW5nIG9yIGxpc3RpbmcgZXZlbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibWVzc2FnZV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik1lc3NhZ2UgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGxpc3Rpbmcgb3Igc2VuZGluZyBtZXNzYWdlcy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InRocmVhZF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlRocmVhZCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gbGlzdGluZyB0aHJlYWRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZHJhZnRfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJEcmFmdCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgZHJhZnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZm9sZGVyX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRm9sZGVyIG9yIGxhYmVsIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBsaXN0aW5nIGZvbGRlcnMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhdHRhY2htZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiQXR0YWNobWVudCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gbGlzdGluZyBtZXNzYWdlIGF0dGFjaG1lbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY29udGFjdF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkNvbnRhY3QgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGxpc3Rpbmcgb3IgY3JlYXRpbmcgY29udGFjdHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJub3RldGFrZXJfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJOb3RldGFrZXIgSUQuIFNldCBhZnRlciBpbnZpdGluZyBhIG5vdGV0YWtlciBib3QgdG8gYSBtZWV0aW5nLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoidGVtcGxhdGVfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJNZXNzYWdlIHRlbXBsYXRlIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyB0ZW1wbGF0ZXMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3b3JrZmxvd19pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IldvcmtmbG93IElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyB3b3JrZmxvd3MuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJzY2hlZHVsZV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNjaGVkdWxlIElEIGZvciBFeHRyYWN0QUkgb3BlcmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImRvbWFpbl9uYW1lIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRG9tYWluIG5hbWUgZm9yIGN1c3RvbSBkb21haW4gb3BlcmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNvbmZpZ3VyYXRpb25faWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJTY2hlZHVsZXIgY29uZmlndXJhdGlvbiBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgYSBjb25maWd1cmF0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5Ijoic2Vzc2lvbl9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNjaGVkdWxlciBzZXNzaW9uIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyBhIHNlc3Npb24uIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJib29raW5nX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiQm9va2luZyBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgYSBib29raW5nLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZ3JvdXBfZXZlbnRfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJHcm91cCBldmVudCBJRCBmb3IgY29sbGFib3JhdGl2ZSBzY2hlZHVsaW5nIHdpdGggbXVsdGlwbGUgcGFydGljaXBhbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5Ijoic2NoZWR1bGVyU2Vzc2lvblRva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJTaG9ydC1saXZlZCBzZXNzaW9uIHRva2VuIGZvciBwdWJsaWMtZmFjaW5nIFNjaGVkdWxlciBlbmRwb2ludHMgKEF2YWlsYWJpbGl0eSwgQm9va2luZ3MpLiBDcmVhdGVkIHZpYSB0aGUgU2Vzc2lvbnMgZW5kcG9pbnQuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ2Ml9zY2hlZHVsZXJfc2x1ZyIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNsdWcgZnJvbSBhIHYyIFNjaGVkdWxlciBwYWdlLiBVc2VkIGZvciBtaWdyYXRpbmcgdjIgc2NoZWR1bGluZyBwYWdlcyB0byB2MyBjb25maWd1cmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InBhZ2VfdG9rZW4iLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJQYWdpbmF0aW9uIGN1cnNvci4gUGFzcyB0aGUgbmV4dF9jdXJzb3IgdmFsdWUgZnJvbSBhIGxpc3QgcmVzcG9uc2UgdG8gZ2V0IHRoZSBuZXh0IHBhZ2Ugb2YgcmVzdWx0cy4iLCJlbmFibGVkIjp0cnVlfV0=)  ## Enable compression to optimize performance  The Email, Calendar, Contacts, and Scheduler APIs return gzip-compressed responses when your request includes the [`Accept-Encoding: gzip`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Accept-Encoding) header. Most HTTP libraries negotiate and decompress gzip responses automatically. With curl, use `--compressed`. Nylas skips compression for responses under about 200 bytes.  Compression pairs well with [query parameters](#query-parameters) that limit the number of objects returned and [field selection](#reduce-response-size-with-field-selection) that limits which fields come back in each object. For the full walkthrough, including webhook, Pub/Sub, and SNS compression, see [Reducing payload size with compression](/docs/dev-guide/best-practices/compression/).  ## Query parameters  Nylas allows you to include query parameters in `GET` requests that return a list of results. Query parameters let you narrow the results Nylas returns, meaning fewer requests to the provider and less data for your application to sift through. For more information, see [Rate limits in Nylas](/docs/dev-guide/platform/rate-limits/).  The table below shows the query parameters you can use for the `GET` requests in the Email, Calendar, Contacts, and Notetaker APIs.  | Endpoint                                                                                          | Query parameters                                                                                                                                                                                                                                                                               | | :------------------------------------------------------------------------------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | | [`GET /v3/grants/<NYLAS_GRANT_ID>/calendars`](/docs/reference/api/calendar/get-all-calendars/)    | `limit`, `page_token`, `metadata_pair`, `select`                                                                                                                                                                                                                                               | | [`GET /v3/grants/<NYLAS_GRANT_ID>/events`](/docs/reference/api/events/get-all-events/)            | `calendar_id` (required), `limit`, `page_token`, `show_cancelled`, `title`, `description`, `ical_uid`, `location`, `start`, `end`, `master_event_id`, `metadata_pair`, `busy`, `updated_before`, `updated_after`, `attendees`, `event_type`, `expand_recurring`, `tentative_as_busy`, `select` | | [`GET /v3/grants/<NYLAS_GRANT_ID>/drafts`](/docs/reference/api/drafts/get-drafts/)                | `limit`, `page_token`, `subject`, `any_email`, `to`, `cc`, `bcc`, `starred`, `thread_id`, `has_attachment`, `query_imap`, `select`                                                                                                                                                             | | [`GET /v3/grants/<NYLAS_GRANT_ID>/messages`](/docs/reference/api/messages/get-messages/)          | `limit`, `page_token`, `subject`, `any_email`, `to`, `from`, `cc`, `bcc`, `in`, `unread`, `starred`, `thread_id`, `received_before`, `received_after`, `has_attachment`, `fields`, `search_query_native`, `metadata_pair`, `query_imap`, `shared_from`, `select`                               | | [`GET /v3/grants/<NYLAS_GRANT_ID>/threads`](/docs/reference/api/threads/get-threads/)             | `limit`, `page_token`, `subject`, `any_email`, `to`, `from`, `cc`, `bcc`, `in`, `unread`, `starred`, `latest_message_before`, `latest_message_after`, `has_attachment`, `search_query_native`, `earliest_message_date`, `shared_folder_id`, `shared_from`, `select`                            | | [`GET /v3/grants/<NYLAS_GRANT_ID>/folders`](/docs/reference/api/folders/get-folder/)              | `limit`, `page_token`, `parent_id`, `include_hidden_folders`, `shared_from`, `single_level`, `select`                                                                                                                                                                                          | | [`GET /v3/grants/<NYLAS_GRANT_ID>/contacts`](/docs/reference/api/contacts/list-contact/)          | `limit`, `page_token`, `email`, `phone_number`, `source`, `group`, `recurse`, `metadata_pair`, `select`                                                                                                                                                                                        | | [`GET /v3/grants/<NYLAS_GRANT_ID>/notetakers`](/docs/reference/api/notetaker/get-all-notetakers/) | `limit`, `page_token`, `prev_page_token`, `join_time_start`, `join_time_end`, `state`, `order_by`, `order_direction`                                                                                                                                                                           |  You can use the `limit` parameter to set the maximum number of results Nylas returns for your request. Nylas recommends setting a lower `limit` if you encounter rate limits on the provider. For more information, see [Avoiding rate limits in Nylas](/docs/dev-guide/best-practices/rate-limits/).  Nylas supports case-insensitive partial matches for some query parameters:  - `description`, `location`, and `title` in [Get all Events requests](/docs/reference/api/events/get-all-events/). - `subject` in [Get all Messages](/docs/reference/api/messages/get-messages/), [Get all Drafts](/docs/reference/api/drafts/get-drafts/), and [Get all Threads](/docs/reference/api/threads/get-threads/) requests.  If the specified field contains the query term, Nylas matches it regardless of the case. For example, if you set the `subject` query parameter to `march` in a Get all Messages request, Nylas might return the following messages:  - \"Company **March** Meeting\" - \"Today in history: Mussolini's **march** on Rome\" - \"Your coupon code: **mARch**\"  Since Nylas matches keywords, it won't return the following messages:  - \"Confirmation code: abc**March**123\" - \"**M**cDonald's golden **arch**es\"  ## Pagination  Nylas might return multiple pages of data when you make a \"Get all\" request (for example, [Get all Events](/docs/reference/api/events/get-all-events/)). When this happens, Nylas includes the `next_cursor` field in its response. You can pass the value of `next_cursor` as the `page_token` query parameter in your next request to get the next page of results.  You can use the `limit` parameter to specify the maximum number of results you want in one page of data. If you see rate limits from the provider, try using a smaller `limit` value.  | Query Parameter | Type    | Description                                                                                                                       | | :-------------- | :------ | :-------------------------------------------------------------------------------------------------------------------------------- | | `limit`         | integer | The number of objects to return, up to a maximum of `200` (defaults to `50`).                                                     | | `page_token`    | string  | An identifier that specifies which page of data to return. This value should be taken from the `next_cursor` response body field. |  ## Updating objects  `PUT` and `PATCH` requests behave similarly in Nylas: when you make a request, Nylas replaces all data in the nested object with the information you define. Because of this, your request might fail if you don't include all mandatory fields.  Nylas doesn't erase the data from fields that you don't include in your request, so you can define only the mandatory fields and any that you want to update.  ## Grant ID patterns  Nylas supports multiple patterns for identifying grants in API calls. This flexibility allows you to reference grants using the identifier that's most convenient for your application, whether that's the Nylas grant ID, the user's email address, an external ID from your system, or a special shorthand syntax.  All endpoint paths that include `{grant_id}` support these patterns. For example, you can use any of these patterns with endpoints like `/v3/grants/{grant_id}/messages`, `/v3/grants/{grant_id}/events`, `/v3/grants/{grant_id}/contacts`, and others.  | Pattern                  | Description                                                                                                                                                                                                             | Authorization           | | :----------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------- | | `<grant_id>`             | The Nylas grant ID (for example, `GET /v3/grants/e19f8e1a-eb1c-4673-b602-ba4a189b18bd/messages`). This is the standard format.                                                                                          | API key or access token | | `grant:<grant_id>`       | Explicitly prefixed Nylas grant ID (for example, `GET /v3/grants/grant:e19f8e1a-eb1c-4673-b602-ba4a189b18bd/messages`). This format is useful for clarity when working with multiple identifier types.                  | API key or access token | | `<email_address>`        | The email address associated with the grant (for example, `GET /v3/grants/user@example.com/messages`). Nylas looks up the grant associated with this email address.                                                     | API key or access token | | `email:<email_address>`  | Explicitly prefixed email address (for example, `GET /v3/grants/email:user@example.com/messages`). This format is useful for clarity when the email address might be ambiguous.                                         | API key or access token | | `external:<external_id>` | An external ID from your system (for example, `GET /v3/grants/external:user-12345/messages`). This allows you to reference grants using your own identifiers. For more information, see the External IDs documentation. | API key or access token | | `me`                     | A special shorthand syntax (for example, `GET /v3/grants/me/messages`). Nylas looks up the grant associated with the request's access token.                                                                            | Access token only       |  The `me` syntax is particularly useful for client-side applications where you authenticate end users with access tokens. You can't use this syntax with API key authorization, because there is no grant associated with an API key.  ## Metadata  You can use the `metadata` object to add key-value pairs to Calendar, Event, Message, Draft, and Contact objects so you can store custom data with them. Contact Groups don't support metadata. Keys and values must be strings, and metadata can't be nested. If you want to filter on metadata, you must write values to one of the five [Nylas-specific keys](#metadata-keys-and-filtering).  For more information, see the [Metadata documentation](/docs/dev-guide/metadata/).  ### Metadata keys and filtering  Nylas reserves five metadata keys (`key1`, `key2`, `key3`, `key4`, `key5`) and indexes their contents. In availability requests, Nylas uses `key5` to identify events that count towards the round-robin calculation. Scheduler sets `key5` to the Configuration ID on the events it books. For more information, see [Group availability and booking best practices](/docs/v3/calendar/group-booking/#round-robin-max-fairness-groups).  You can add values to each of these reserved keys, and filter by them with the `metadata_pair` query parameter, as in the following examples:  - `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/calendars?metadata_pair=key1:on-site` - `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/events?calendar_id=<CALENDAR_ID>&metadata_pair=key1:on-site` - `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/contacts?metadata_pair=key1:customer-123`  You can't combine `metadata_pair` with provider filters. For example, `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/calendars?metadata_pair=key1:plan-party&title=Birthday` returns an error. Event and Calendar queries accept `calendar_id`, `start`, `end`, and pagination parameters alongside `metadata_pair`. When you filter Messages or Drafts with `metadata_pair`, you can combine it only with `limit`, `page_token`, `select`, and `fields`. All other query parameters, including date filters like `received_before` and `received_after`, count as provider filters, and Nylas returns an error.  Results filtered by `metadata_pair` aren't returned in date order. Nylas pages through them oldest-tagged first, in the order metadata was first added to each object, so recently tagged objects appear on the last pages. To find them, follow `next_cursor` until the last page. The order of objects within a single page isn't guaranteed.  For Contacts, you can't combine `metadata_pair` with `email`, `phone_number`, `group`, `recurse`, or a non-default `source`. Pagination with `limit` and `page_token` is supported. Metadata is owned by Nylas and is never written to the provider's contact or vCard. Omitting `metadata` from an update preserves it, sending an object replaces it, and sending `{}` clears it.  ## Reduce response size with field selection  Field selection allows you to use the `select` query parameter to specify which fields you want Nylas to include in the response.  You can use field selection for all Nylas API endpoints, _except_ the following:  - All `DELETE` endpoints. - All Attachments endpoints. - All Smart Compose endpoints. - The Send Message endpoint. - The Create a Draft endpoint.  Field selection helps to reduce the size of the response, improves latency, and helps you avoid rate limiting issues. You can also use it in cases where you want to avoid working with information from your users that you think might be sensitive.  Field selection can evaluate top-level object fields only. You cannot use it to return only nested fields.  <div id=\"admonition-info\">📝 <b>Note</b>: Nylas strongly suggests you always use field selection, so you only get the data that you need.</div>  For example, the following request specifies Nylas should return only the `id` and `name` fields of the Calendar object.  ```bash curl --request GET \\   --url 'https://api.us.nylas.com/v3/grants/me/calendars?select=id,name' ```  The response payload includes only the `id` and `name` fields in the `data` object, as in the example below.  ```json {   \"request_id\": \"5fa64c92-e840-4357-86b9-2aa364d35b88\",   \"data\": [     {       \"id\": \"5d3qmne77v32r8l4phyuksl2x\",       \"name\": \"My Calendar\"     },     {       \"id\": \"5d3qmne77v32r23aphyuksl2x\",       \"name\": \"My Calendar 2\"     }   ] } ```  ## Nylas encoding  Response bodies are always UTF-8 encoded JSON objects, unless explicitly documented otherwise. 

    The version of the OpenAPI document: v3
    Generated by OpenAPI Generator (https://openapi-generator.tech)

    Do not edit the class manually.
"""  # noqa: E501


__version__ = "0.1.0"

# Define package exports
__all__ = [
    "AmazonSNSNotificationsApi",
    "AppMigrationApi",
    "ApplicationLevelTemplatesApi",
    "ApplicationLevelWorkflowsApi",
    "ApplicationsApi",
    "AttachmentsApi",
    "AuthenticationAPIsApi",
    "AvailabilityApi",
    "BookingsApi",
    "CalendarApi",
    "ConfigurationsApi",
    "ConnectorCredentialsApi",
    "ConnectorsIntegrationsApi",
    "ContactsApi",
    "DataMigrationApi",
    "DraftsApi",
    "EventsApi",
    "FoldersApi",
    "GrantLevelTemplatesApi",
    "GrantLevelWorkflowsApi",
    "GroupEventsApi",
    "IAMCredentialsApi",
    "IAMPrincipalsApi",
    "ListsApi",
    "ManageAPIKeysApi",
    "ManageDomainsApi",
    "ManageGrantsApi",
    "MessagesApi",
    "NotetakerApi",
    "NotetakerConfigurationsApi",
    "PoliciesApi",
    "PubSubNotificationsApi",
    "RoomResourcesApi",
    "RulesApi",
    "SendAlertsApi",
    "SendEventsApi",
    "SessionsApi",
    "SignaturesApi",
    "SmartComposeApi",
    "StandaloneNotetakerApi",
    "ThreadsApi",
    "TrackingEventsApi",
    "TransactionalSendApi",
    "WebhookNotificationsApi",
    "WorkspacesApi",
    "V2RedirectsApi",
    "ApiResponse",
    "ApiClient",
    "Configuration",
    "OpenApiException",
    "ApiTypeError",
    "ApiValueError",
    "ApiKeyError",
    "ApiAttributeError",
    "ApiException",
    "AddCallbackUri200Response",
    "AddCallbackUriRequest",
    "AddListItemsRequest",
    "AdminConsent",
    "AlertRule",
    "AlertRuleRequest",
    "AmazonSnsInputPayload",
    "AndroidCallbackwSettings",
    "AndroidCallbackwSettingsSettings",
    "Appearance",
    "ApplicationObject",
    "ApplicationObjectBranding",
    "ApplicationObjectCallbackUrisInner",
    "ApplicationObjectHostedAuthentication",
    "ApplicationObjectIdpSettings",
    "Attachment",
    "AttachmentMetadata",
    "AttachmentTransactionalSend",
    "AutoConferencing",
    "AutoConferencingAutocreate",
    "AutodetectObject",
    "AutogroupWorkspace200Response",
    "AutogroupWorkspace200ResponseData",
    "AutogroupWorkspace429Response",
    "AutogroupWorkspaceRequest",
    "AvailabilityBuffer",
    "AvailabilityOpenHours",
    "AvailabilityResponse",
    "AvailabilityRules",
    "AvailabilitySpecificTimeAvailability",
    "AvailabilityTimeSlot",
    "BatchEventOperation",
    "Booking",
    "BookingCancelled",
    "BookingConfirm",
    "BookingConfirmed",
    "BookingConfirmedData",
    "BookingConfirmedDataOrganizer",
    "BookingCreate",
    "BookingCreateAdditionalGuestsInner",
    "BookingCreateGuest",
    "BookingCreateParticipantsInner",
    "BookingOrganizer",
    "BookingUpdate",
    "BookingUpdateGroup",
    "BookingUpdateGuest",
    "ByoAuth201Response",
    "ByoAuthRequest",
    "Calendar",
    "CalendarCommon",
    "CalendarSync",
    "CalendarSyncRules",
    "CalendarSyncRulesEventSelectionInner",
    "CalendarSyncRulesParticipantFilter",
    "CleanMessagesRequest",
    "ClientCredentials",
    "CommonResponse",
    "CommonResponseWithCursor",
    "CompleteAttachmentUploadSession200Response",
    "CompleteAttachmentUploadSession200ResponseData",
    "CompleteAttachmentUploadSession404Response",
    "CompleteAttachmentUploadSession404ResponseError",
    "CompleteAttachmentUploadSession409Response",
    "CompleteAttachmentUploadSession409ResponseError",
    "CompleteAttachmentUploadSession410Response",
    "CompleteAttachmentUploadSession410ResponseError",
    "CompleteAttachmentUploadSession422Response",
    "CompleteAttachmentUploadSession422ResponseError",
    "ConfigResolution",
    "ConfigResolutionFieldsValue",
    "ConfigResolutionFieldsValueNormalization",
    "ConfigResolutionFieldsValueNormalizationDependency",
    "ConfigResolutionLayersInner",
    "Configuration",
    "Configuration2",
    "ConfigurationAppearance",
    "ConfigurationAvailability",
    "ConfigurationAvailabilityOpenHours",
    "ConfigurationAvailabilityRules",
    "ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner",
    "ConfigurationEventBooking",
    "ConfigurationEventBookingRemindersInner",
    "ConfigurationParticipants",
    "ConfigurationParticipantsAvailability",
    "ConfigurationParticipantsBooking",
    "ConfigurationParticipantsSpecificTimeAvailabilityInner",
    "ConfigurationScheduler",
    "ConfigurationSchedulerAdditionalFields",
    "ConfigurationSchedulerEmailTemplate",
    "ConfigurationSchedulerEmailTemplateBookingConfirmed",
    "ConfigurationSchedulerNotetakerSettings",
    "ConfigurationUpdate",
    "ConnectorObject",
    "ConnectorOverride",
    "Contact",
    "ContactConflictError",
    "ContactConflictErrorError",
    "ContactEmail",
    "ContactGroup",
    "ContactGroupId",
    "ContactImAddress",
    "ContactPhoneNumber",
    "ContactPhysicalAddress",
    "ContactSource",
    "ContactWebPage",
    "ContactWithPicture",
    "Counts",
    "CreateApiKey200Response",
    "CreateApiKey200ResponseData",
    "CreateApiKeyRequest",
    "CreateAppLevelTemplateRequest",
    "CreateAttachmentUploadSession201Response",
    "CreateAttachmentUploadSession201ResponseData",
    "CreateAttachmentUploadSession400Response",
    "CreateAttachmentUploadSession400ResponseError",
    "CreateAttachmentUploadSession401Response",
    "CreateAttachmentUploadSession401ResponseError",
    "CreateAttachmentUploadSession404Response",
    "CreateAttachmentUploadSession404ResponseError",
    "CreateAttachmentUploadSession500Response",
    "CreateAttachmentUploadSession500ResponseError",
    "CreateAttachmentUploadSessionRequest",
    "CreateCalendarRequest",
    "CreateConnector201Response",
    "CreateConnectorRequest",
    "CreateCredential201Response",
    "CreateCredentialRequest",
    "CreateDomain200Response",
    "CreateDomainRequest",
    "CreateFolder",
    "CreateGroupEventRequest",
    "CreateGroupEventRequestConferencing",
    "CreateGroupEventRequestParticipantsInner",
    "CreateGroupEventRequestWhen",
    "CreateIamCredential200Response",
    "CreateIamPrincipal200Response",
    "CreateList201Response",
    "CreateListRequest",
    "CreateNotetakerConfigRequest",
    "CreatePolicy200Response",
    "CreatePolicyRequest",
    "CreatePolicyRequestLimits",
    "CreatePolicyRequestSpamDetection",
    "CreateRule201Response",
    "CreateRuleRequest",
    "CreateRuleRequestActionsInner",
    "CreateRuleRequestMatch",
    "CreateRuleRequestMatchConditionsInner",
    "CreateRuleRequestMatchConditionsInnerValue",
    "CreateSendAlertRule201Response",
    "CreateWorkflowRequest",
    "CreateWorkflowRequestFrom",
    "CreateWorkspace200Response",
    "CreateWorkspaceRequest",
    "CreatedCredential",
    "Credential",
    "CredentialCreate",
    "CredentialObject",
    "CredentialOverride",
    "CredentialOverrideSettings",
    "CredentialUpdate",
    "Data",
    "Data1",
    "DeleteApiKey200Response",
    "DeleteBookingsId200Response",
    "DeleteBookingsIdRequest",
    "DeleteCredentialById200Response",
    "DeleteIamPrincipal200Response",
    "DeleteSignature200Response",
    "DeleteSignature200ResponseData",
    "DestinationInputPayload",
    "DestinationUpdatePayload",
    "Detail",
    "DetectProviderByEmail200Response",
    "DetectProviderByEmail400Response",
    "DetectProviderByEmail400ResponseError",
    "DomainObject",
    "DomainVerificationRequest",
    "DomainVerificationRequestOptions",
    "DomainVerificationResponse",
    "DomainVerificationResponseAttempt",
    "DomainVerificationResponseAttemptOptions",
    "Draft",
    "DraftTrackingOptions",
    "Drafts",
    "Drafts1",
    "Drafts1AttachmentsInner",
    "DraftsAttachmentsInner",
    "DraftsCustomHeadersInner",
    "DraftsTrackingOptions",
    "EWS",
    "EWS1",
    "EWS1Settings",
    "EngagementCounts",
    "EngagementRates",
    "Error",
    "Error1",
    "Error10",
    "Error10Error",
    "Error11",
    "Error11Error",
    "Error12",
    "Error12Error",
    "Error13",
    "Error13Error",
    "Error13ErrorDetailsInner",
    "Error14",
    "Error14Error",
    "Error1Error",
    "Error2",
    "Error2Error",
    "Error3",
    "Error3Error",
    "Error4",
    "Error4Error",
    "Error5",
    "Error5Error",
    "Error6",
    "Error6Error",
    "Error7",
    "Error7Error",
    "Error8",
    "Error8Error",
    "Error9",
    "Error9Error",
    "ErrorError",
    "ErrorErrorDetails",
    "ErrorSchema",
    "ErrorSchemaError",
    "EventBatchRequest",
    "EventBatchResult",
    "EventBatchResultError",
    "EventCommon",
    "EventCommonCreator",
    "EventConferencingRequest",
    "EventConferencingResponse",
    "EventConferencingResponseDetails",
    "EventCreate",
    "EventDate",
    "EventDatespan",
    "EventParticipantsCreateUpdate",
    "EventParticipantsInner",
    "EventReminders",
    "EventRemindersCreate",
    "EventRemindersOverridesInner",
    "EventResources",
    "EventSendRsvp",
    "EventStatus",
    "EventSync",
    "EventTime",
    "EventTimespan",
    "EventUpdate",
    "EventVisibility",
    "EventWhen",
    "EventWhenResponse",
    "EventWhenResponseAnyOf",
    "EventWhenResponseAnyOf1",
    "EventWhenResponseAnyOf2",
    "ExchangeCode",
    "ExchangeOauth2TokenRequest",
    "Folder",
    "FreebusyRequest",
    "GetAllCallbackUris200Response",
    "GetAllGrants200Response",
    "GetAllWorkspaces200Response",
    "GetApplication200Response",
    "GetConnectorAll200Response",
    "GetConnectorByProvider200Response",
    "GetCredentialAll200Response",
    "GetDomain200Response",
    "GetDomainInfo200Response",
    "GetGrantById200Response",
    "GetIamCredential200Response",
    "GetMessageSendEvents200Response",
    "GetMessageTrackingEvents200Response",
    "GetMockPayloadInput",
    "GetSendBreakdown200Response",
    "GetSendEvent200Response",
    "GetSendSummary200Response",
    "GetSendTimeseries200Response",
    "GetTrackingBreakdown200Response",
    "GetTrackingEvent200Response",
    "GetTrackingSummary200Response",
    "GetTrackingTimeseries200Response",
    "GoToMeeting",
    "GoToMeetingDetails",
    "Google",
    "GoogleBulkAuth",
    "GoogleBulkAuthSettings",
    "GoogleMeet",
    "GoogleMeetDetails",
    "GoogleSettings",
    "GrantObject",
    "GrantRuleEvaluationObject",
    "GrantRuleEvaluationObjectAppliedActions",
    "GrantRuleEvaluationObjectEvaluationInput",
    "GrantSettingsObject",
    "GroupBooking",
    "GroupConfiguration",
    "GroupConfiguration1",
    "GroupConfiguration1AllOfData",
    "GroupConfigurationGroupBooking",
    "GroupConfigurationGroupBookingRemindersInner",
    "GroupConfigurationScheduler",
    "GroupConfigurationSchedulerEmailTemplate",
    "GroupConfigurationSchedulerEmailTemplateBookingConfirmed",
    "GroupConfigurationUpdate",
    "GroupEventInfo",
    "GroupEventInfoParticipantsInner",
    "ICSSendError",
    "ICSSendErrorSendIcsError",
    "ICloud",
    "ICloud1",
    "ICloud1Settings",
    "IMAP",
    "IMAP1",
    "IMAP1Settings",
    "ImportGroupEventResponse",
    "ImportGroupEventResponseImportFailedInner",
    "ImportGroupEventsRequestInner",
    "ImportGroupEventsRequestInnerExceptionsInner",
    "ImportGroupEventsRequestInnerExceptionsInnerParticipantsInner",
    "InfoOauth2Token200Response",
    "InfoOauth2Token200ResponseData",
    "InfoOauth2Token400Response",
    "InfoOauth2Token400ResponseError",
    "InlineObject",
    "InlineObject1",
    "InlineObject10",
    "InlineObject10Error",
    "InlineObject11",
    "InlineObject11Data",
    "InlineObject12",
    "InlineObject12Error",
    "InlineObject13",
    "InlineObject14",
    "InlineObject14Error",
    "InlineObject15",
    "InlineObject15Data",
    "InlineObject16",
    "InlineObject16Data",
    "InlineObject17",
    "InlineObject17Data",
    "InlineObject17DataData",
    "InlineObject18",
    "InlineObject19",
    "InlineObject19DataInner",
    "InlineObject1Error",
    "InlineObject2",
    "InlineObject20",
    "InlineObject20Error",
    "InlineObject21",
    "InlineObject21Data",
    "InlineObject22",
    "InlineObject22Error",
    "InlineObject23",
    "InlineObject23Data",
    "InlineObject24",
    "InlineObject24Data",
    "InlineObject25",
    "InlineObject25Error",
    "InlineObject26",
    "InlineObject26DataInner",
    "InlineObject27",
    "InlineObject27Data",
    "InlineObject28",
    "InlineObject28Data",
    "InlineObject29",
    "InlineObject29Data",
    "InlineObject3",
    "InlineObject30",
    "InlineObject30Error",
    "InlineObject31",
    "InlineObject32",
    "InlineObject33",
    "InlineObject33DataInner",
    "InlineObject34",
    "InlineObject35",
    "InlineObject36",
    "InlineObject36Data",
    "InlineObject37",
    "InlineObject38",
    "InlineObject39",
    "InlineObject4",
    "InlineObject40",
    "InlineObject41",
    "InlineObject42",
    "InlineObject43",
    "InlineObject44",
    "InlineObject45",
    "InlineObject46",
    "InlineObject47",
    "InlineObject48",
    "InlineObject49",
    "InlineObject5",
    "InlineObject50",
    "InlineObject51",
    "InlineObject51AllOfData",
    "InlineObject52",
    "InlineObject52DataInner",
    "InlineObject52DataInnerTimeSlotsInner",
    "InlineObject53",
    "InlineObject54",
    "InlineObject55",
    "InlineObject56",
    "InlineObject56AllOfData",
    "InlineObject57",
    "InlineObject58",
    "InlineObject59",
    "InlineObject5DataInner",
    "InlineObject6",
    "InlineObject60",
    "InlineObject61",
    "InlineObject62",
    "InlineObject63",
    "InlineObject64",
    "InlineObject65",
    "InlineObject65AllOfData",
    "InlineObject66",
    "InlineObject66AllOfData",
    "InlineObject67",
    "InlineObject68",
    "InlineObject68AllOfData",
    "InlineObject68AllOfDataAllOfErrorsInner",
    "InlineObject69",
    "InlineObject6AllOfData",
    "InlineObject7",
    "InlineObject70",
    "InlineObject71",
    "InlineObject71AllOfData",
    "InlineObject72",
    "InlineObject73",
    "InlineObject74",
    "InlineObject74AllOfData",
    "InlineObject74AllOfDataAllOfHistoryInner",
    "InlineObject75",
    "InlineObject75Data",
    "InlineObject76",
    "InlineObject77",
    "InlineObject77Error",
    "InlineObject78",
    "InlineObject79",
    "InlineObject79Error",
    "InlineObject7DataInner",
    "InlineObject8",
    "InlineObject80",
    "InlineObject80Data",
    "InlineObject81",
    "InlineObject81Data",
    "InlineObject82",
    "InlineObject82Error",
    "InlineObject83",
    "InlineObject84",
    "InlineObject84Error",
    "InlineObject85",
    "InlineObject86",
    "InlineObject86Error",
    "InlineObject87",
    "InlineObject87AllOfDataInner",
    "InlineObject88",
    "InlineObject89",
    "InlineObject89DataInner",
    "InlineObject89DataInnerEvent",
    "InlineObject8Error",
    "InlineObject9",
    "InlineObject90",
    "InlineObject91",
    "InlineObject92",
    "InlineObject93",
    "InlineObject93AllOfData",
    "InlineObject94",
    "InlineObject95",
    "InlineObject96",
    "InlineObject97",
    "InlineObject98",
    "InlineObject98AllOfData",
    "InlineObject9Error",
    "IosCallbackwSettings",
    "IosCallbackwSettingsSettings",
    "JsCallbackwSettings",
    "JsCallbackwSettingsSettings",
    "ListDomains200Response",
    "ListIamCredentials200Response",
    "ListIamPrincipals200Response",
    "ListItemObject",
    "ListListItems200Response",
    "ListLists200Response",
    "ListObject",
    "ListPolicies200Response",
    "ListRuleEvaluations200Response",
    "ListRules200Response",
    "ListRules200ResponseData",
    "ListSendAlertRules200Response",
    "ListSendEvents200Response",
    "ListTrackingEvents200Response",
    "LocationInner",
    "ManuallyAssignWorkspace200Response",
    "ManuallyAssignWorkspace200ResponseData",
    "ManuallyAssignWorkspaceRequest",
    "MeetingSettings",
    "MeetingSettingsAllOfTranscriptionSettings",
    "MeetingSettingsCommon",
    "MeetingSettingsCommonActionItemsSettings",
    "MeetingSettingsCommonSummarySettings",
    "Message",
    "MessageHeader",
    "MessageJunkReason",
    "MessageJunkReasonSpamDetection",
    "MessageJunkReasonSpamDetectionSymbolsInner",
    "MessageParticipant",
    "MessageParticipantResponse",
    "MessageSendResponse",
    "MessageTrackingOptions",
    "MessageUpdatePayload",
    "Messages",
    "Microsoft",
    "MicrosoftBulkAuth",
    "MicrosoftBulkAuthSettings",
    "MicrosoftSettings",
    "MicrosoftTeams",
    "MicrosoftTeamsDetails",
    "MigrationGetJobs200Response",
    "MigrationImportV2App200Response",
    "MigrationJob",
    "MigrationLinkV2v3Apps200Response",
    "MigrationSnapshotBatchClone200Response",
    "MigrationSnapshotBatchClone200ResponseData",
    "MigrationSnapshotBatchCloneRequest",
    "Model400",
    "Model400Error",
    "Model401",
    "Model401Error",
    "Model403",
    "Model403Error",
    "Model404",
    "Model404Error",
    "Notetaker",
    "NotetakerHistoryEvent",
    "NotetakerHistoryEventData",
    "NotetakerHistoryEventDataEvent",
    "NotetakerHistoryEventDataMedia",
    "NotetakerMedia",
    "NotetakerMediaActionItems",
    "NotetakerMediaRecording",
    "NotetakerMediaSummary",
    "NotetakerMediaThumbnail",
    "NotetakerMediaTranscript",
    "NotetakerSettings",
    "NotetakerSettingsActionItemsSettings",
    "NotetakerSettingsSummarySettings",
    "NotetakerSettingsTranscriptionSettings",
    "Notetakers",
    "NylasAgentAccount",
    "NylasAgentAccount1",
    "NylasAgentAccount1Settings",
    "OnJoinMessage",
    "OnParticipantJoinMessage",
    "Organizer",
    "OverridesInner",
    "PatchBookingsIdRequest",
    "PatchCredentialByIdRequest",
    "PatchGrantByIdRequest",
    "PolicyObject",
    "PolicyObjectLimits",
    "PolicyObjectSpamDetection",
    "PostAvailabilityRequest",
    "PostAvailabilityRequestParticipantsInner",
    "PostConfigurationsRequest",
    "PostContactRequest",
    "PostDraftRequestDraft",
    "PostSessionsRequest",
    "PostSignatureRequest",
    "Principal",
    "PrincipalCreate",
    "PrincipalUpdate",
    "PropertiesNotetakerSettings",
    "PubsubInputPayload",
    "PutCalendarsIdRequest",
    "PutConfigurationsIdRequest",
    "PutContactRequest",
    "PutDraftsIdRequestDraft",
    "PutGrantSettingRequest",
    "PutGroupEventRequest",
    "PutGroupEventRequestConferencing",
    "PutPubsubByIdRequest",
    "PutSignatureRequest",
    "PutSnsByIdRequest",
    "RateStatus",
    "RateTile",
    "RedirectURIObject",
    "RefreshAccessToken",
    "RefreshToken",
    "RefreshTokenSettings",
    "RemoveListItemsRequest",
    "RenderAppLevelTemplateRequest",
    "RenderTemplateHtmlRequest",
    "Resource",
    "ResourceBinding",
    "RuleObject",
    "RuleObjectActionsInner",
    "RuleObjectMatch",
    "RuleObjectMatchConditionsInner",
    "RuleObjectMatchConditionsInnerValue",
    "Schedules",
    "SchedulesStatus",
    "SendBreakdown",
    "SendBreakdownRowsInner",
    "SendEvent",
    "SendFinding",
    "SendFindingEvidence",
    "SendMessage",
    "SendMessageMessage",
    "SendMessageRecipientsInner",
    "SendMessageRecipientsInnerEventsInner",
    "SendMessageRequest",
    "SendMessageRequest1Message",
    "SendMessageRequestAttachmentsInner",
    "SendMessageRequestBccInner",
    "SendMessageRequestCcInner",
    "SendMessageRequestCustomHeadersInner",
    "SendMessageRequestFromInner",
    "SendMessageRequestReplyToInner",
    "SendMessageRequestTemplate",
    "SendMessageRequestToInner",
    "SendMessageRequestTrackingOptions",
    "SendSummary",
    "SendSummaryHealth",
    "SendSummaryMetrics",
    "SendSummaryMetricsBounceRate",
    "SendSummaryMetricsComplaintRate",
    "SendSummaryMetricsDeliveryRate",
    "SendTestEventInput",
    "SendTimeseries",
    "SendTimeseriesBucketsInner",
    "SendTransactionalEmail200Response",
    "SendTransactionalEmailRequest",
    "SendTransactionalEmailRequest1Message",
    "SendTransactionalEmailRequestBccInner",
    "SendTransactionalEmailRequestFrom",
    "SendTransactionalEmailRequestTemplate",
    "SendTransactionalEmailRequestTrackingOptions",
    "ServiceAccount",
    "Signature",
    "SkypeForBusiness",
    "SkypeForBusinessDetails",
    "SkypeForConsumer",
    "SkypeForConsumerDetails",
    "SmartCompose",
    "SmartComposeSuggestion",
    "StandaloneNotetaker",
    "StandaloneNotetakerHistoryEvent",
    "StandaloneNotetakerHistoryEventData",
    "StandardConfiguration",
    "StandardConfiguration1",
    "StandardConfiguration1AllOfData",
    "StandardConfigurationAvailability",
    "StandardConfigurationAvailabilityAvailabilityRules",
    "StandardConfigurationAvailabilityAvailabilityRulesBuffer",
    "StandardConfigurationEventBooking",
    "StandardConfigurationEventBookingRemindersInner",
    "StandardConfigurationParticipantsInner",
    "StandardConfigurationParticipantsInnerAvailability",
    "StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner",
    "StandardConfigurationParticipantsInnerBooking",
    "StandardConfigurationScheduler",
    "StandardConfigurationSchedulerAdditionalFields",
    "StandardConfigurationSchedulerAdditionalFieldsExampleField",
    "StandardConfigurationSchedulerEmailTemplate",
    "StandardConfigurationSchedulerEmailTemplateBookingConfirmed",
    "TeamsForBusiness",
    "TeamsForBusinessDetails",
    "Template",
    "Thread",
    "ThreadParticipantsInner",
    "TimeSlot",
    "TrackingBreakdown",
    "TrackingBreakdownRowsInner",
    "TrackingEvent",
    "TrackingMessage",
    "TrackingMessageClicks",
    "TrackingMessageClicksLinksInner",
    "TrackingMessageEventsInner",
    "TrackingMessageOpens",
    "TrackingMessageTracking",
    "TrackingSummary",
    "TrackingSummaryMetrics",
    "TrackingTimeseries",
    "TrackingTimeseriesBucketsInner",
    "TransactionalSendMessage",
    "TransactionalSendMessageTemplate",
    "TransactionalSendMessageTrackingOptions",
    "TranslateV2idToProviderId200Response",
    "TranslateV2idToProviderIdRequest",
    "TranslateV2v3Id",
    "TranslateV2v3IdTranslationsInner",
    "UpdateAppLevelTemplateRequest",
    "UpdateConnectorByProviderRequest",
    "UpdateDomain200Response",
    "UpdateDomain200ResponseData",
    "UpdateDomainRequest",
    "UpdateFolder",
    "UpdateListRequest",
    "UpdateNotetakerConfigRequest",
    "UpdateNotetakerRequest",
    "UpdatePolicyRequest",
    "UpdatePolicyRequestLimits",
    "UpdatePolicyRequestSpamDetection",
    "UpdateRuleRequest",
    "UpdateRuleRequestActionsInner",
    "UpdateRuleRequestMatch",
    "UpdateRuleRequestMatchConditionsInner",
    "UpdateRuleRequestMatchConditionsInnerValue",
    "UpdateThreadPayload",
    "UpdateWorkflowRequest",
    "UpdateWorkspaceRequest",
    "ValidateTimeSlotRequest",
    "VerifyDomain200Response",
    "VideoOutput",
    "VirtualCalendar",
    "VirtualCalendarSettings",
    "VirtualCalendars",
    "WebDesktopCallbackNoSettings",
    "WebEx",
    "WebExDetails",
    "Window",
    "Workflow",
    "WorkflowFrom",
    "WorkspaceObject",
    "Yahoo",
    "YahooSettings",
    "Zoom",
    "ZoomMeeting",
    "ZoomMeetingDetails",
    "ZoomMeetings",
    "ZoomMeetingsSettings",
    "ZoomSettings",
]

# import apis into sdk package
from nylas_python_sdk.api.amazon_sns_notifications_api import AmazonSNSNotificationsApi as AmazonSNSNotificationsApi
from nylas_python_sdk.api.app_migration_api import AppMigrationApi as AppMigrationApi
from nylas_python_sdk.api.application_level_templates_api import ApplicationLevelTemplatesApi as ApplicationLevelTemplatesApi
from nylas_python_sdk.api.application_level_workflows_api import ApplicationLevelWorkflowsApi as ApplicationLevelWorkflowsApi
from nylas_python_sdk.api.applications_api import ApplicationsApi as ApplicationsApi
from nylas_python_sdk.api.attachments_api import AttachmentsApi as AttachmentsApi
from nylas_python_sdk.api.authentication_apis_api import AuthenticationAPIsApi as AuthenticationAPIsApi
from nylas_python_sdk.api.availability_api import AvailabilityApi as AvailabilityApi
from nylas_python_sdk.api.bookings_api import BookingsApi as BookingsApi
from nylas_python_sdk.api.calendar_api import CalendarApi as CalendarApi
from nylas_python_sdk.api.configurations_api import ConfigurationsApi as ConfigurationsApi
from nylas_python_sdk.api.connector_credentials_api import ConnectorCredentialsApi as ConnectorCredentialsApi
from nylas_python_sdk.api.connectors_integrations_api import ConnectorsIntegrationsApi as ConnectorsIntegrationsApi
from nylas_python_sdk.api.contacts_api import ContactsApi as ContactsApi
from nylas_python_sdk.api.data_migration_api import DataMigrationApi as DataMigrationApi
from nylas_python_sdk.api.drafts_api import DraftsApi as DraftsApi
from nylas_python_sdk.api.events_api import EventsApi as EventsApi
from nylas_python_sdk.api.folders_api import FoldersApi as FoldersApi
from nylas_python_sdk.api.grant_level_templates_api import GrantLevelTemplatesApi as GrantLevelTemplatesApi
from nylas_python_sdk.api.grant_level_workflows_api import GrantLevelWorkflowsApi as GrantLevelWorkflowsApi
from nylas_python_sdk.api.group_events_api import GroupEventsApi as GroupEventsApi
from nylas_python_sdk.api.iam_credentials_api import IAMCredentialsApi as IAMCredentialsApi
from nylas_python_sdk.api.iam_principals_api import IAMPrincipalsApi as IAMPrincipalsApi
from nylas_python_sdk.api.lists_api import ListsApi as ListsApi
from nylas_python_sdk.api.manage_api_keys_api import ManageAPIKeysApi as ManageAPIKeysApi
from nylas_python_sdk.api.manage_domains_api import ManageDomainsApi as ManageDomainsApi
from nylas_python_sdk.api.manage_grants_api import ManageGrantsApi as ManageGrantsApi
from nylas_python_sdk.api.messages_api import MessagesApi as MessagesApi
from nylas_python_sdk.api.notetaker_api import NotetakerApi as NotetakerApi
from nylas_python_sdk.api.notetaker_configurations_api import NotetakerConfigurationsApi as NotetakerConfigurationsApi
from nylas_python_sdk.api.policies_api import PoliciesApi as PoliciesApi
from nylas_python_sdk.api.pub_sub_notifications_api import PubSubNotificationsApi as PubSubNotificationsApi
from nylas_python_sdk.api.room_resources_api import RoomResourcesApi as RoomResourcesApi
from nylas_python_sdk.api.rules_api import RulesApi as RulesApi
from nylas_python_sdk.api.send_alerts_api import SendAlertsApi as SendAlertsApi
from nylas_python_sdk.api.send_events_api import SendEventsApi as SendEventsApi
from nylas_python_sdk.api.sessions_api import SessionsApi as SessionsApi
from nylas_python_sdk.api.signatures_api import SignaturesApi as SignaturesApi
from nylas_python_sdk.api.smart_compose_api import SmartComposeApi as SmartComposeApi
from nylas_python_sdk.api.standalone_notetaker_api import StandaloneNotetakerApi as StandaloneNotetakerApi
from nylas_python_sdk.api.threads_api import ThreadsApi as ThreadsApi
from nylas_python_sdk.api.tracking_events_api import TrackingEventsApi as TrackingEventsApi
from nylas_python_sdk.api.transactional_send_api import TransactionalSendApi as TransactionalSendApi
from nylas_python_sdk.api.webhook_notifications_api import WebhookNotificationsApi as WebhookNotificationsApi
from nylas_python_sdk.api.workspaces_api import WorkspacesApi as WorkspacesApi
from nylas_python_sdk.api.v2_redirects_api import V2RedirectsApi as V2RedirectsApi

# import ApiClient
from nylas_python_sdk.api_response import ApiResponse as ApiResponse
from nylas_python_sdk.api_client import ApiClient as ApiClient
from nylas_python_sdk.configuration import Configuration as Configuration
from nylas_python_sdk.exceptions import OpenApiException as OpenApiException
from nylas_python_sdk.exceptions import ApiTypeError as ApiTypeError
from nylas_python_sdk.exceptions import ApiValueError as ApiValueError
from nylas_python_sdk.exceptions import ApiKeyError as ApiKeyError
from nylas_python_sdk.exceptions import ApiAttributeError as ApiAttributeError
from nylas_python_sdk.exceptions import ApiException as ApiException

# import models into sdk package
from nylas_python_sdk.models.add_callback_uri200_response import AddCallbackUri200Response as AddCallbackUri200Response
from nylas_python_sdk.models.add_callback_uri_request import AddCallbackUriRequest as AddCallbackUriRequest
from nylas_python_sdk.models.add_list_items_request import AddListItemsRequest as AddListItemsRequest
from nylas_python_sdk.models.admin_consent import AdminConsent as AdminConsent
from nylas_python_sdk.models.alert_rule import AlertRule as AlertRule
from nylas_python_sdk.models.alert_rule_request import AlertRuleRequest as AlertRuleRequest
from nylas_python_sdk.models.amazon_sns_input_payload import AmazonSnsInputPayload as AmazonSnsInputPayload
from nylas_python_sdk.models.android_callbackw_settings import AndroidCallbackwSettings as AndroidCallbackwSettings
from nylas_python_sdk.models.android_callbackw_settings_settings import AndroidCallbackwSettingsSettings as AndroidCallbackwSettingsSettings
from nylas_python_sdk.models.appearance import Appearance as Appearance
from nylas_python_sdk.models.application_object import ApplicationObject as ApplicationObject
from nylas_python_sdk.models.application_object_branding import ApplicationObjectBranding as ApplicationObjectBranding
from nylas_python_sdk.models.application_object_callback_uris_inner import ApplicationObjectCallbackUrisInner as ApplicationObjectCallbackUrisInner
from nylas_python_sdk.models.application_object_hosted_authentication import ApplicationObjectHostedAuthentication as ApplicationObjectHostedAuthentication
from nylas_python_sdk.models.application_object_idp_settings import ApplicationObjectIdpSettings as ApplicationObjectIdpSettings
from nylas_python_sdk.models.attachment import Attachment as Attachment
from nylas_python_sdk.models.attachment_metadata import AttachmentMetadata as AttachmentMetadata
from nylas_python_sdk.models.attachment_transactional_send import AttachmentTransactionalSend as AttachmentTransactionalSend
from nylas_python_sdk.models.auto_conferencing import AutoConferencing as AutoConferencing
from nylas_python_sdk.models.auto_conferencing_autocreate import AutoConferencingAutocreate as AutoConferencingAutocreate
from nylas_python_sdk.models.autodetect_object import AutodetectObject as AutodetectObject
from nylas_python_sdk.models.autogroup_workspace200_response import AutogroupWorkspace200Response as AutogroupWorkspace200Response
from nylas_python_sdk.models.autogroup_workspace200_response_data import AutogroupWorkspace200ResponseData as AutogroupWorkspace200ResponseData
from nylas_python_sdk.models.autogroup_workspace429_response import AutogroupWorkspace429Response as AutogroupWorkspace429Response
from nylas_python_sdk.models.autogroup_workspace_request import AutogroupWorkspaceRequest as AutogroupWorkspaceRequest
from nylas_python_sdk.models.availability_buffer import AvailabilityBuffer as AvailabilityBuffer
from nylas_python_sdk.models.availability_open_hours import AvailabilityOpenHours as AvailabilityOpenHours
from nylas_python_sdk.models.availability_response import AvailabilityResponse as AvailabilityResponse
from nylas_python_sdk.models.availability_rules import AvailabilityRules as AvailabilityRules
from nylas_python_sdk.models.availability_specific_time_availability import AvailabilitySpecificTimeAvailability as AvailabilitySpecificTimeAvailability
from nylas_python_sdk.models.availability_time_slot import AvailabilityTimeSlot as AvailabilityTimeSlot
from nylas_python_sdk.models.batch_event_operation import BatchEventOperation as BatchEventOperation
from nylas_python_sdk.models.booking import Booking as Booking
from nylas_python_sdk.models.booking_cancelled import BookingCancelled as BookingCancelled
from nylas_python_sdk.models.booking_confirm import BookingConfirm as BookingConfirm
from nylas_python_sdk.models.booking_confirmed import BookingConfirmed as BookingConfirmed
from nylas_python_sdk.models.booking_confirmed_data import BookingConfirmedData as BookingConfirmedData
from nylas_python_sdk.models.booking_confirmed_data_organizer import BookingConfirmedDataOrganizer as BookingConfirmedDataOrganizer
from nylas_python_sdk.models.booking_create import BookingCreate as BookingCreate
from nylas_python_sdk.models.booking_create_additional_guests_inner import BookingCreateAdditionalGuestsInner as BookingCreateAdditionalGuestsInner
from nylas_python_sdk.models.booking_create_guest import BookingCreateGuest as BookingCreateGuest
from nylas_python_sdk.models.booking_create_participants_inner import BookingCreateParticipantsInner as BookingCreateParticipantsInner
from nylas_python_sdk.models.booking_organizer import BookingOrganizer as BookingOrganizer
from nylas_python_sdk.models.booking_update import BookingUpdate as BookingUpdate
from nylas_python_sdk.models.booking_update_group import BookingUpdateGroup as BookingUpdateGroup
from nylas_python_sdk.models.booking_update_guest import BookingUpdateGuest as BookingUpdateGuest
from nylas_python_sdk.models.byo_auth201_response import ByoAuth201Response as ByoAuth201Response
from nylas_python_sdk.models.byo_auth_request import ByoAuthRequest as ByoAuthRequest
from nylas_python_sdk.models.calendar import Calendar as Calendar
from nylas_python_sdk.models.calendar_common import CalendarCommon as CalendarCommon
from nylas_python_sdk.models.calendar_sync import CalendarSync as CalendarSync
from nylas_python_sdk.models.calendar_sync_rules import CalendarSyncRules as CalendarSyncRules
from nylas_python_sdk.models.calendar_sync_rules_event_selection_inner import CalendarSyncRulesEventSelectionInner as CalendarSyncRulesEventSelectionInner
from nylas_python_sdk.models.calendar_sync_rules_participant_filter import CalendarSyncRulesParticipantFilter as CalendarSyncRulesParticipantFilter
from nylas_python_sdk.models.clean_messages_request import CleanMessagesRequest as CleanMessagesRequest
from nylas_python_sdk.models.client_credentials import ClientCredentials as ClientCredentials
from nylas_python_sdk.models.common_response import CommonResponse as CommonResponse
from nylas_python_sdk.models.common_response_with_cursor import CommonResponseWithCursor as CommonResponseWithCursor
from nylas_python_sdk.models.complete_attachment_upload_session200_response import CompleteAttachmentUploadSession200Response as CompleteAttachmentUploadSession200Response
from nylas_python_sdk.models.complete_attachment_upload_session200_response_data import CompleteAttachmentUploadSession200ResponseData as CompleteAttachmentUploadSession200ResponseData
from nylas_python_sdk.models.complete_attachment_upload_session404_response import CompleteAttachmentUploadSession404Response as CompleteAttachmentUploadSession404Response
from nylas_python_sdk.models.complete_attachment_upload_session404_response_error import CompleteAttachmentUploadSession404ResponseError as CompleteAttachmentUploadSession404ResponseError
from nylas_python_sdk.models.complete_attachment_upload_session409_response import CompleteAttachmentUploadSession409Response as CompleteAttachmentUploadSession409Response
from nylas_python_sdk.models.complete_attachment_upload_session409_response_error import CompleteAttachmentUploadSession409ResponseError as CompleteAttachmentUploadSession409ResponseError
from nylas_python_sdk.models.complete_attachment_upload_session410_response import CompleteAttachmentUploadSession410Response as CompleteAttachmentUploadSession410Response
from nylas_python_sdk.models.complete_attachment_upload_session410_response_error import CompleteAttachmentUploadSession410ResponseError as CompleteAttachmentUploadSession410ResponseError
from nylas_python_sdk.models.complete_attachment_upload_session422_response import CompleteAttachmentUploadSession422Response as CompleteAttachmentUploadSession422Response
from nylas_python_sdk.models.complete_attachment_upload_session422_response_error import CompleteAttachmentUploadSession422ResponseError as CompleteAttachmentUploadSession422ResponseError
from nylas_python_sdk.models.config_resolution import ConfigResolution as ConfigResolution
from nylas_python_sdk.models.config_resolution_fields_value import ConfigResolutionFieldsValue as ConfigResolutionFieldsValue
from nylas_python_sdk.models.config_resolution_fields_value_normalization import ConfigResolutionFieldsValueNormalization as ConfigResolutionFieldsValueNormalization
from nylas_python_sdk.models.config_resolution_fields_value_normalization_dependency import ConfigResolutionFieldsValueNormalizationDependency as ConfigResolutionFieldsValueNormalizationDependency
from nylas_python_sdk.models.config_resolution_layers_inner import ConfigResolutionLayersInner as ConfigResolutionLayersInner
from nylas_python_sdk.models.configuration import Configuration as Configuration
from nylas_python_sdk.models.configuration2 import Configuration2 as Configuration2
from nylas_python_sdk.models.configuration_appearance import ConfigurationAppearance as ConfigurationAppearance
from nylas_python_sdk.models.configuration_availability import ConfigurationAvailability as ConfigurationAvailability
from nylas_python_sdk.models.configuration_availability_open_hours import ConfigurationAvailabilityOpenHours as ConfigurationAvailabilityOpenHours
from nylas_python_sdk.models.configuration_availability_rules import ConfigurationAvailabilityRules as ConfigurationAvailabilityRules
from nylas_python_sdk.models.configuration_availability_rules_default_specific_time_availability_inner import ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner as ConfigurationAvailabilityRulesDefaultSpecificTimeAvailabilityInner
from nylas_python_sdk.models.configuration_event_booking import ConfigurationEventBooking as ConfigurationEventBooking
from nylas_python_sdk.models.configuration_event_booking_reminders_inner import ConfigurationEventBookingRemindersInner as ConfigurationEventBookingRemindersInner
from nylas_python_sdk.models.configuration_participants import ConfigurationParticipants as ConfigurationParticipants
from nylas_python_sdk.models.configuration_participants_availability import ConfigurationParticipantsAvailability as ConfigurationParticipantsAvailability
from nylas_python_sdk.models.configuration_participants_booking import ConfigurationParticipantsBooking as ConfigurationParticipantsBooking
from nylas_python_sdk.models.configuration_participants_specific_time_availability_inner import ConfigurationParticipantsSpecificTimeAvailabilityInner as ConfigurationParticipantsSpecificTimeAvailabilityInner
from nylas_python_sdk.models.configuration_scheduler import ConfigurationScheduler as ConfigurationScheduler
from nylas_python_sdk.models.configuration_scheduler_additional_fields import ConfigurationSchedulerAdditionalFields as ConfigurationSchedulerAdditionalFields
from nylas_python_sdk.models.configuration_scheduler_email_template import ConfigurationSchedulerEmailTemplate as ConfigurationSchedulerEmailTemplate
from nylas_python_sdk.models.configuration_scheduler_email_template_booking_confirmed import ConfigurationSchedulerEmailTemplateBookingConfirmed as ConfigurationSchedulerEmailTemplateBookingConfirmed
from nylas_python_sdk.models.configuration_scheduler_notetaker_settings import ConfigurationSchedulerNotetakerSettings as ConfigurationSchedulerNotetakerSettings
from nylas_python_sdk.models.configuration_update import ConfigurationUpdate as ConfigurationUpdate
from nylas_python_sdk.models.connector_object import ConnectorObject as ConnectorObject
from nylas_python_sdk.models.connector_override import ConnectorOverride as ConnectorOverride
from nylas_python_sdk.models.contact import Contact as Contact
from nylas_python_sdk.models.contact_conflict_error import ContactConflictError as ContactConflictError
from nylas_python_sdk.models.contact_conflict_error_error import ContactConflictErrorError as ContactConflictErrorError
from nylas_python_sdk.models.contact_email import ContactEmail as ContactEmail
from nylas_python_sdk.models.contact_group import ContactGroup as ContactGroup
from nylas_python_sdk.models.contact_group_id import ContactGroupId as ContactGroupId
from nylas_python_sdk.models.contact_im_address import ContactImAddress as ContactImAddress
from nylas_python_sdk.models.contact_phone_number import ContactPhoneNumber as ContactPhoneNumber
from nylas_python_sdk.models.contact_physical_address import ContactPhysicalAddress as ContactPhysicalAddress
from nylas_python_sdk.models.contact_source import ContactSource as ContactSource
from nylas_python_sdk.models.contact_web_page import ContactWebPage as ContactWebPage
from nylas_python_sdk.models.contact_with_picture import ContactWithPicture as ContactWithPicture
from nylas_python_sdk.models.counts import Counts as Counts
from nylas_python_sdk.models.create_api_key200_response import CreateApiKey200Response as CreateApiKey200Response
from nylas_python_sdk.models.create_api_key200_response_data import CreateApiKey200ResponseData as CreateApiKey200ResponseData
from nylas_python_sdk.models.create_api_key_request import CreateApiKeyRequest as CreateApiKeyRequest
from nylas_python_sdk.models.create_app_level_template_request import CreateAppLevelTemplateRequest as CreateAppLevelTemplateRequest
from nylas_python_sdk.models.create_attachment_upload_session201_response import CreateAttachmentUploadSession201Response as CreateAttachmentUploadSession201Response
from nylas_python_sdk.models.create_attachment_upload_session201_response_data import CreateAttachmentUploadSession201ResponseData as CreateAttachmentUploadSession201ResponseData
from nylas_python_sdk.models.create_attachment_upload_session400_response import CreateAttachmentUploadSession400Response as CreateAttachmentUploadSession400Response
from nylas_python_sdk.models.create_attachment_upload_session400_response_error import CreateAttachmentUploadSession400ResponseError as CreateAttachmentUploadSession400ResponseError
from nylas_python_sdk.models.create_attachment_upload_session401_response import CreateAttachmentUploadSession401Response as CreateAttachmentUploadSession401Response
from nylas_python_sdk.models.create_attachment_upload_session401_response_error import CreateAttachmentUploadSession401ResponseError as CreateAttachmentUploadSession401ResponseError
from nylas_python_sdk.models.create_attachment_upload_session404_response import CreateAttachmentUploadSession404Response as CreateAttachmentUploadSession404Response
from nylas_python_sdk.models.create_attachment_upload_session404_response_error import CreateAttachmentUploadSession404ResponseError as CreateAttachmentUploadSession404ResponseError
from nylas_python_sdk.models.create_attachment_upload_session500_response import CreateAttachmentUploadSession500Response as CreateAttachmentUploadSession500Response
from nylas_python_sdk.models.create_attachment_upload_session500_response_error import CreateAttachmentUploadSession500ResponseError as CreateAttachmentUploadSession500ResponseError
from nylas_python_sdk.models.create_attachment_upload_session_request import CreateAttachmentUploadSessionRequest as CreateAttachmentUploadSessionRequest
from nylas_python_sdk.models.create_calendar_request import CreateCalendarRequest as CreateCalendarRequest
from nylas_python_sdk.models.create_connector201_response import CreateConnector201Response as CreateConnector201Response
from nylas_python_sdk.models.create_connector_request import CreateConnectorRequest as CreateConnectorRequest
from nylas_python_sdk.models.create_credential201_response import CreateCredential201Response as CreateCredential201Response
from nylas_python_sdk.models.create_credential_request import CreateCredentialRequest as CreateCredentialRequest
from nylas_python_sdk.models.create_domain200_response import CreateDomain200Response as CreateDomain200Response
from nylas_python_sdk.models.create_domain_request import CreateDomainRequest as CreateDomainRequest
from nylas_python_sdk.models.create_folder import CreateFolder as CreateFolder
from nylas_python_sdk.models.create_group_event_request import CreateGroupEventRequest as CreateGroupEventRequest
from nylas_python_sdk.models.create_group_event_request_conferencing import CreateGroupEventRequestConferencing as CreateGroupEventRequestConferencing
from nylas_python_sdk.models.create_group_event_request_participants_inner import CreateGroupEventRequestParticipantsInner as CreateGroupEventRequestParticipantsInner
from nylas_python_sdk.models.create_group_event_request_when import CreateGroupEventRequestWhen as CreateGroupEventRequestWhen
from nylas_python_sdk.models.create_iam_credential200_response import CreateIamCredential200Response as CreateIamCredential200Response
from nylas_python_sdk.models.create_iam_principal200_response import CreateIamPrincipal200Response as CreateIamPrincipal200Response
from nylas_python_sdk.models.create_list201_response import CreateList201Response as CreateList201Response
from nylas_python_sdk.models.create_list_request import CreateListRequest as CreateListRequest
from nylas_python_sdk.models.create_notetaker_config_request import CreateNotetakerConfigRequest as CreateNotetakerConfigRequest
from nylas_python_sdk.models.create_policy200_response import CreatePolicy200Response as CreatePolicy200Response
from nylas_python_sdk.models.create_policy_request import CreatePolicyRequest as CreatePolicyRequest
from nylas_python_sdk.models.create_policy_request_limits import CreatePolicyRequestLimits as CreatePolicyRequestLimits
from nylas_python_sdk.models.create_policy_request_spam_detection import CreatePolicyRequestSpamDetection as CreatePolicyRequestSpamDetection
from nylas_python_sdk.models.create_rule201_response import CreateRule201Response as CreateRule201Response
from nylas_python_sdk.models.create_rule_request import CreateRuleRequest as CreateRuleRequest
from nylas_python_sdk.models.create_rule_request_actions_inner import CreateRuleRequestActionsInner as CreateRuleRequestActionsInner
from nylas_python_sdk.models.create_rule_request_match import CreateRuleRequestMatch as CreateRuleRequestMatch
from nylas_python_sdk.models.create_rule_request_match_conditions_inner import CreateRuleRequestMatchConditionsInner as CreateRuleRequestMatchConditionsInner
from nylas_python_sdk.models.create_rule_request_match_conditions_inner_value import CreateRuleRequestMatchConditionsInnerValue as CreateRuleRequestMatchConditionsInnerValue
from nylas_python_sdk.models.create_send_alert_rule201_response import CreateSendAlertRule201Response as CreateSendAlertRule201Response
from nylas_python_sdk.models.create_workflow_request import CreateWorkflowRequest as CreateWorkflowRequest
from nylas_python_sdk.models.create_workflow_request_from import CreateWorkflowRequestFrom as CreateWorkflowRequestFrom
from nylas_python_sdk.models.create_workspace200_response import CreateWorkspace200Response as CreateWorkspace200Response
from nylas_python_sdk.models.create_workspace_request import CreateWorkspaceRequest as CreateWorkspaceRequest
from nylas_python_sdk.models.created_credential import CreatedCredential as CreatedCredential
from nylas_python_sdk.models.credential import Credential as Credential
from nylas_python_sdk.models.credential_create import CredentialCreate as CredentialCreate
from nylas_python_sdk.models.credential_object import CredentialObject as CredentialObject
from nylas_python_sdk.models.credential_override import CredentialOverride as CredentialOverride
from nylas_python_sdk.models.credential_override_settings import CredentialOverrideSettings as CredentialOverrideSettings
from nylas_python_sdk.models.credential_update import CredentialUpdate as CredentialUpdate
from nylas_python_sdk.models.data import Data as Data
from nylas_python_sdk.models.data1 import Data1 as Data1
from nylas_python_sdk.models.delete_api_key200_response import DeleteApiKey200Response as DeleteApiKey200Response
from nylas_python_sdk.models.delete_bookings_id200_response import DeleteBookingsId200Response as DeleteBookingsId200Response
from nylas_python_sdk.models.delete_bookings_id_request import DeleteBookingsIdRequest as DeleteBookingsIdRequest
from nylas_python_sdk.models.delete_credential_by_id200_response import DeleteCredentialById200Response as DeleteCredentialById200Response
from nylas_python_sdk.models.delete_iam_principal200_response import DeleteIamPrincipal200Response as DeleteIamPrincipal200Response
from nylas_python_sdk.models.delete_signature200_response import DeleteSignature200Response as DeleteSignature200Response
from nylas_python_sdk.models.delete_signature200_response_data import DeleteSignature200ResponseData as DeleteSignature200ResponseData
from nylas_python_sdk.models.destination_input_payload import DestinationInputPayload as DestinationInputPayload
from nylas_python_sdk.models.destination_update_payload import DestinationUpdatePayload as DestinationUpdatePayload
from nylas_python_sdk.models.detail import Detail as Detail
from nylas_python_sdk.models.detect_provider_by_email200_response import DetectProviderByEmail200Response as DetectProviderByEmail200Response
from nylas_python_sdk.models.detect_provider_by_email400_response import DetectProviderByEmail400Response as DetectProviderByEmail400Response
from nylas_python_sdk.models.detect_provider_by_email400_response_error import DetectProviderByEmail400ResponseError as DetectProviderByEmail400ResponseError
from nylas_python_sdk.models.domain_object import DomainObject as DomainObject
from nylas_python_sdk.models.domain_verification_request import DomainVerificationRequest as DomainVerificationRequest
from nylas_python_sdk.models.domain_verification_request_options import DomainVerificationRequestOptions as DomainVerificationRequestOptions
from nylas_python_sdk.models.domain_verification_response import DomainVerificationResponse as DomainVerificationResponse
from nylas_python_sdk.models.domain_verification_response_attempt import DomainVerificationResponseAttempt as DomainVerificationResponseAttempt
from nylas_python_sdk.models.domain_verification_response_attempt_options import DomainVerificationResponseAttemptOptions as DomainVerificationResponseAttemptOptions
from nylas_python_sdk.models.draft import Draft as Draft
from nylas_python_sdk.models.draft_tracking_options import DraftTrackingOptions as DraftTrackingOptions
from nylas_python_sdk.models.drafts import Drafts as Drafts
from nylas_python_sdk.models.drafts1 import Drafts1 as Drafts1
from nylas_python_sdk.models.drafts1_attachments_inner import Drafts1AttachmentsInner as Drafts1AttachmentsInner
from nylas_python_sdk.models.drafts_attachments_inner import DraftsAttachmentsInner as DraftsAttachmentsInner
from nylas_python_sdk.models.drafts_custom_headers_inner import DraftsCustomHeadersInner as DraftsCustomHeadersInner
from nylas_python_sdk.models.drafts_tracking_options import DraftsTrackingOptions as DraftsTrackingOptions
from nylas_python_sdk.models.ews import EWS as EWS
from nylas_python_sdk.models.ews1 import EWS1 as EWS1
from nylas_python_sdk.models.ews1_settings import EWS1Settings as EWS1Settings
from nylas_python_sdk.models.engagement_counts import EngagementCounts as EngagementCounts
from nylas_python_sdk.models.engagement_rates import EngagementRates as EngagementRates
from nylas_python_sdk.models.error import Error as Error
from nylas_python_sdk.models.error1 import Error1 as Error1
from nylas_python_sdk.models.error10 import Error10 as Error10
from nylas_python_sdk.models.error10_error import Error10Error as Error10Error
from nylas_python_sdk.models.error11 import Error11 as Error11
from nylas_python_sdk.models.error11_error import Error11Error as Error11Error
from nylas_python_sdk.models.error12 import Error12 as Error12
from nylas_python_sdk.models.error12_error import Error12Error as Error12Error
from nylas_python_sdk.models.error13 import Error13 as Error13
from nylas_python_sdk.models.error13_error import Error13Error as Error13Error
from nylas_python_sdk.models.error13_error_details_inner import Error13ErrorDetailsInner as Error13ErrorDetailsInner
from nylas_python_sdk.models.error14 import Error14 as Error14
from nylas_python_sdk.models.error14_error import Error14Error as Error14Error
from nylas_python_sdk.models.error1_error import Error1Error as Error1Error
from nylas_python_sdk.models.error2 import Error2 as Error2
from nylas_python_sdk.models.error2_error import Error2Error as Error2Error
from nylas_python_sdk.models.error3 import Error3 as Error3
from nylas_python_sdk.models.error3_error import Error3Error as Error3Error
from nylas_python_sdk.models.error4 import Error4 as Error4
from nylas_python_sdk.models.error4_error import Error4Error as Error4Error
from nylas_python_sdk.models.error5 import Error5 as Error5
from nylas_python_sdk.models.error5_error import Error5Error as Error5Error
from nylas_python_sdk.models.error6 import Error6 as Error6
from nylas_python_sdk.models.error6_error import Error6Error as Error6Error
from nylas_python_sdk.models.error7 import Error7 as Error7
from nylas_python_sdk.models.error7_error import Error7Error as Error7Error
from nylas_python_sdk.models.error8 import Error8 as Error8
from nylas_python_sdk.models.error8_error import Error8Error as Error8Error
from nylas_python_sdk.models.error9 import Error9 as Error9
from nylas_python_sdk.models.error9_error import Error9Error as Error9Error
from nylas_python_sdk.models.error_error import ErrorError as ErrorError
from nylas_python_sdk.models.error_error_details import ErrorErrorDetails as ErrorErrorDetails
from nylas_python_sdk.models.error_schema import ErrorSchema as ErrorSchema
from nylas_python_sdk.models.error_schema_error import ErrorSchemaError as ErrorSchemaError
from nylas_python_sdk.models.event_batch_request import EventBatchRequest as EventBatchRequest
from nylas_python_sdk.models.event_batch_result import EventBatchResult as EventBatchResult
from nylas_python_sdk.models.event_batch_result_error import EventBatchResultError as EventBatchResultError
from nylas_python_sdk.models.event_common import EventCommon as EventCommon
from nylas_python_sdk.models.event_common_creator import EventCommonCreator as EventCommonCreator
from nylas_python_sdk.models.event_conferencing_request import EventConferencingRequest as EventConferencingRequest
from nylas_python_sdk.models.event_conferencing_response import EventConferencingResponse as EventConferencingResponse
from nylas_python_sdk.models.event_conferencing_response_details import EventConferencingResponseDetails as EventConferencingResponseDetails
from nylas_python_sdk.models.event_create import EventCreate as EventCreate
from nylas_python_sdk.models.event_date import EventDate as EventDate
from nylas_python_sdk.models.event_datespan import EventDatespan as EventDatespan
from nylas_python_sdk.models.event_participants_create_update import EventParticipantsCreateUpdate as EventParticipantsCreateUpdate
from nylas_python_sdk.models.event_participants_inner import EventParticipantsInner as EventParticipantsInner
from nylas_python_sdk.models.event_reminders import EventReminders as EventReminders
from nylas_python_sdk.models.event_reminders_create import EventRemindersCreate as EventRemindersCreate
from nylas_python_sdk.models.event_reminders_overrides_inner import EventRemindersOverridesInner as EventRemindersOverridesInner
from nylas_python_sdk.models.event_resources import EventResources as EventResources
from nylas_python_sdk.models.event_send_rsvp import EventSendRsvp as EventSendRsvp
from nylas_python_sdk.models.event_status import EventStatus as EventStatus
from nylas_python_sdk.models.event_sync import EventSync as EventSync
from nylas_python_sdk.models.event_time import EventTime as EventTime
from nylas_python_sdk.models.event_timespan import EventTimespan as EventTimespan
from nylas_python_sdk.models.event_update import EventUpdate as EventUpdate
from nylas_python_sdk.models.event_visibility import EventVisibility as EventVisibility
from nylas_python_sdk.models.event_when import EventWhen as EventWhen
from nylas_python_sdk.models.event_when_response import EventWhenResponse as EventWhenResponse
from nylas_python_sdk.models.event_when_response_any_of import EventWhenResponseAnyOf as EventWhenResponseAnyOf
from nylas_python_sdk.models.event_when_response_any_of1 import EventWhenResponseAnyOf1 as EventWhenResponseAnyOf1
from nylas_python_sdk.models.event_when_response_any_of2 import EventWhenResponseAnyOf2 as EventWhenResponseAnyOf2
from nylas_python_sdk.models.exchange_code import ExchangeCode as ExchangeCode
from nylas_python_sdk.models.exchange_oauth2_token_request import ExchangeOauth2TokenRequest as ExchangeOauth2TokenRequest
from nylas_python_sdk.models.folder import Folder as Folder
from nylas_python_sdk.models.freebusy_request import FreebusyRequest as FreebusyRequest
from nylas_python_sdk.models.get_all_callback_uris200_response import GetAllCallbackUris200Response as GetAllCallbackUris200Response
from nylas_python_sdk.models.get_all_grants200_response import GetAllGrants200Response as GetAllGrants200Response
from nylas_python_sdk.models.get_all_workspaces200_response import GetAllWorkspaces200Response as GetAllWorkspaces200Response
from nylas_python_sdk.models.get_application200_response import GetApplication200Response as GetApplication200Response
from nylas_python_sdk.models.get_connector_all200_response import GetConnectorAll200Response as GetConnectorAll200Response
from nylas_python_sdk.models.get_connector_by_provider200_response import GetConnectorByProvider200Response as GetConnectorByProvider200Response
from nylas_python_sdk.models.get_credential_all200_response import GetCredentialAll200Response as GetCredentialAll200Response
from nylas_python_sdk.models.get_domain200_response import GetDomain200Response as GetDomain200Response
from nylas_python_sdk.models.get_domain_info200_response import GetDomainInfo200Response as GetDomainInfo200Response
from nylas_python_sdk.models.get_grant_by_id200_response import GetGrantById200Response as GetGrantById200Response
from nylas_python_sdk.models.get_iam_credential200_response import GetIamCredential200Response as GetIamCredential200Response
from nylas_python_sdk.models.get_message_send_events200_response import GetMessageSendEvents200Response as GetMessageSendEvents200Response
from nylas_python_sdk.models.get_message_tracking_events200_response import GetMessageTrackingEvents200Response as GetMessageTrackingEvents200Response
from nylas_python_sdk.models.get_mock_payload_input import GetMockPayloadInput as GetMockPayloadInput
from nylas_python_sdk.models.get_send_breakdown200_response import GetSendBreakdown200Response as GetSendBreakdown200Response
from nylas_python_sdk.models.get_send_event200_response import GetSendEvent200Response as GetSendEvent200Response
from nylas_python_sdk.models.get_send_summary200_response import GetSendSummary200Response as GetSendSummary200Response
from nylas_python_sdk.models.get_send_timeseries200_response import GetSendTimeseries200Response as GetSendTimeseries200Response
from nylas_python_sdk.models.get_tracking_breakdown200_response import GetTrackingBreakdown200Response as GetTrackingBreakdown200Response
from nylas_python_sdk.models.get_tracking_event200_response import GetTrackingEvent200Response as GetTrackingEvent200Response
from nylas_python_sdk.models.get_tracking_summary200_response import GetTrackingSummary200Response as GetTrackingSummary200Response
from nylas_python_sdk.models.get_tracking_timeseries200_response import GetTrackingTimeseries200Response as GetTrackingTimeseries200Response
from nylas_python_sdk.models.go_to_meeting import GoToMeeting as GoToMeeting
from nylas_python_sdk.models.go_to_meeting_details import GoToMeetingDetails as GoToMeetingDetails
from nylas_python_sdk.models.google import Google as Google
from nylas_python_sdk.models.google_bulk_auth import GoogleBulkAuth as GoogleBulkAuth
from nylas_python_sdk.models.google_bulk_auth_settings import GoogleBulkAuthSettings as GoogleBulkAuthSettings
from nylas_python_sdk.models.google_meet import GoogleMeet as GoogleMeet
from nylas_python_sdk.models.google_meet_details import GoogleMeetDetails as GoogleMeetDetails
from nylas_python_sdk.models.google_settings import GoogleSettings as GoogleSettings
from nylas_python_sdk.models.grant_object import GrantObject as GrantObject
from nylas_python_sdk.models.grant_rule_evaluation_object import GrantRuleEvaluationObject as GrantRuleEvaluationObject
from nylas_python_sdk.models.grant_rule_evaluation_object_applied_actions import GrantRuleEvaluationObjectAppliedActions as GrantRuleEvaluationObjectAppliedActions
from nylas_python_sdk.models.grant_rule_evaluation_object_evaluation_input import GrantRuleEvaluationObjectEvaluationInput as GrantRuleEvaluationObjectEvaluationInput
from nylas_python_sdk.models.grant_settings_object import GrantSettingsObject as GrantSettingsObject
from nylas_python_sdk.models.group_booking import GroupBooking as GroupBooking
from nylas_python_sdk.models.group_configuration import GroupConfiguration as GroupConfiguration
from nylas_python_sdk.models.group_configuration1 import GroupConfiguration1 as GroupConfiguration1
from nylas_python_sdk.models.group_configuration1_all_of_data import GroupConfiguration1AllOfData as GroupConfiguration1AllOfData
from nylas_python_sdk.models.group_configuration_group_booking import GroupConfigurationGroupBooking as GroupConfigurationGroupBooking
from nylas_python_sdk.models.group_configuration_group_booking_reminders_inner import GroupConfigurationGroupBookingRemindersInner as GroupConfigurationGroupBookingRemindersInner
from nylas_python_sdk.models.group_configuration_scheduler import GroupConfigurationScheduler as GroupConfigurationScheduler
from nylas_python_sdk.models.group_configuration_scheduler_email_template import GroupConfigurationSchedulerEmailTemplate as GroupConfigurationSchedulerEmailTemplate
from nylas_python_sdk.models.group_configuration_scheduler_email_template_booking_confirmed import GroupConfigurationSchedulerEmailTemplateBookingConfirmed as GroupConfigurationSchedulerEmailTemplateBookingConfirmed
from nylas_python_sdk.models.group_configuration_update import GroupConfigurationUpdate as GroupConfigurationUpdate
from nylas_python_sdk.models.group_event_info import GroupEventInfo as GroupEventInfo
from nylas_python_sdk.models.group_event_info_participants_inner import GroupEventInfoParticipantsInner as GroupEventInfoParticipantsInner
from nylas_python_sdk.models.ics_send_error import ICSSendError as ICSSendError
from nylas_python_sdk.models.ics_send_error_send_ics_error import ICSSendErrorSendIcsError as ICSSendErrorSendIcsError
from nylas_python_sdk.models.i_cloud import ICloud as ICloud
from nylas_python_sdk.models.i_cloud1 import ICloud1 as ICloud1
from nylas_python_sdk.models.i_cloud1_settings import ICloud1Settings as ICloud1Settings
from nylas_python_sdk.models.imap import IMAP as IMAP
from nylas_python_sdk.models.imap1 import IMAP1 as IMAP1
from nylas_python_sdk.models.imap1_settings import IMAP1Settings as IMAP1Settings
from nylas_python_sdk.models.import_group_event_response import ImportGroupEventResponse as ImportGroupEventResponse
from nylas_python_sdk.models.import_group_event_response_import_failed_inner import ImportGroupEventResponseImportFailedInner as ImportGroupEventResponseImportFailedInner
from nylas_python_sdk.models.import_group_events_request_inner import ImportGroupEventsRequestInner as ImportGroupEventsRequestInner
from nylas_python_sdk.models.import_group_events_request_inner_exceptions_inner import ImportGroupEventsRequestInnerExceptionsInner as ImportGroupEventsRequestInnerExceptionsInner
from nylas_python_sdk.models.import_group_events_request_inner_exceptions_inner_participants_inner import ImportGroupEventsRequestInnerExceptionsInnerParticipantsInner as ImportGroupEventsRequestInnerExceptionsInnerParticipantsInner
from nylas_python_sdk.models.info_oauth2_token200_response import InfoOauth2Token200Response as InfoOauth2Token200Response
from nylas_python_sdk.models.info_oauth2_token200_response_data import InfoOauth2Token200ResponseData as InfoOauth2Token200ResponseData
from nylas_python_sdk.models.info_oauth2_token400_response import InfoOauth2Token400Response as InfoOauth2Token400Response
from nylas_python_sdk.models.info_oauth2_token400_response_error import InfoOauth2Token400ResponseError as InfoOauth2Token400ResponseError
from nylas_python_sdk.models.inline_object import InlineObject as InlineObject
from nylas_python_sdk.models.inline_object1 import InlineObject1 as InlineObject1
from nylas_python_sdk.models.inline_object10 import InlineObject10 as InlineObject10
from nylas_python_sdk.models.inline_object10_error import InlineObject10Error as InlineObject10Error
from nylas_python_sdk.models.inline_object11 import InlineObject11 as InlineObject11
from nylas_python_sdk.models.inline_object11_data import InlineObject11Data as InlineObject11Data
from nylas_python_sdk.models.inline_object12 import InlineObject12 as InlineObject12
from nylas_python_sdk.models.inline_object12_error import InlineObject12Error as InlineObject12Error
from nylas_python_sdk.models.inline_object13 import InlineObject13 as InlineObject13
from nylas_python_sdk.models.inline_object14 import InlineObject14 as InlineObject14
from nylas_python_sdk.models.inline_object14_error import InlineObject14Error as InlineObject14Error
from nylas_python_sdk.models.inline_object15 import InlineObject15 as InlineObject15
from nylas_python_sdk.models.inline_object15_data import InlineObject15Data as InlineObject15Data
from nylas_python_sdk.models.inline_object16 import InlineObject16 as InlineObject16
from nylas_python_sdk.models.inline_object16_data import InlineObject16Data as InlineObject16Data
from nylas_python_sdk.models.inline_object17 import InlineObject17 as InlineObject17
from nylas_python_sdk.models.inline_object17_data import InlineObject17Data as InlineObject17Data
from nylas_python_sdk.models.inline_object17_data_data import InlineObject17DataData as InlineObject17DataData
from nylas_python_sdk.models.inline_object18 import InlineObject18 as InlineObject18
from nylas_python_sdk.models.inline_object19 import InlineObject19 as InlineObject19
from nylas_python_sdk.models.inline_object19_data_inner import InlineObject19DataInner as InlineObject19DataInner
from nylas_python_sdk.models.inline_object1_error import InlineObject1Error as InlineObject1Error
from nylas_python_sdk.models.inline_object2 import InlineObject2 as InlineObject2
from nylas_python_sdk.models.inline_object20 import InlineObject20 as InlineObject20
from nylas_python_sdk.models.inline_object20_error import InlineObject20Error as InlineObject20Error
from nylas_python_sdk.models.inline_object21 import InlineObject21 as InlineObject21
from nylas_python_sdk.models.inline_object21_data import InlineObject21Data as InlineObject21Data
from nylas_python_sdk.models.inline_object22 import InlineObject22 as InlineObject22
from nylas_python_sdk.models.inline_object22_error import InlineObject22Error as InlineObject22Error
from nylas_python_sdk.models.inline_object23 import InlineObject23 as InlineObject23
from nylas_python_sdk.models.inline_object23_data import InlineObject23Data as InlineObject23Data
from nylas_python_sdk.models.inline_object24 import InlineObject24 as InlineObject24
from nylas_python_sdk.models.inline_object24_data import InlineObject24Data as InlineObject24Data
from nylas_python_sdk.models.inline_object25 import InlineObject25 as InlineObject25
from nylas_python_sdk.models.inline_object25_error import InlineObject25Error as InlineObject25Error
from nylas_python_sdk.models.inline_object26 import InlineObject26 as InlineObject26
from nylas_python_sdk.models.inline_object26_data_inner import InlineObject26DataInner as InlineObject26DataInner
from nylas_python_sdk.models.inline_object27 import InlineObject27 as InlineObject27
from nylas_python_sdk.models.inline_object27_data import InlineObject27Data as InlineObject27Data
from nylas_python_sdk.models.inline_object28 import InlineObject28 as InlineObject28
from nylas_python_sdk.models.inline_object28_data import InlineObject28Data as InlineObject28Data
from nylas_python_sdk.models.inline_object29 import InlineObject29 as InlineObject29
from nylas_python_sdk.models.inline_object29_data import InlineObject29Data as InlineObject29Data
from nylas_python_sdk.models.inline_object3 import InlineObject3 as InlineObject3
from nylas_python_sdk.models.inline_object30 import InlineObject30 as InlineObject30
from nylas_python_sdk.models.inline_object30_error import InlineObject30Error as InlineObject30Error
from nylas_python_sdk.models.inline_object31 import InlineObject31 as InlineObject31
from nylas_python_sdk.models.inline_object32 import InlineObject32 as InlineObject32
from nylas_python_sdk.models.inline_object33 import InlineObject33 as InlineObject33
from nylas_python_sdk.models.inline_object33_data_inner import InlineObject33DataInner as InlineObject33DataInner
from nylas_python_sdk.models.inline_object34 import InlineObject34 as InlineObject34
from nylas_python_sdk.models.inline_object35 import InlineObject35 as InlineObject35
from nylas_python_sdk.models.inline_object36 import InlineObject36 as InlineObject36
from nylas_python_sdk.models.inline_object36_data import InlineObject36Data as InlineObject36Data
from nylas_python_sdk.models.inline_object37 import InlineObject37 as InlineObject37
from nylas_python_sdk.models.inline_object38 import InlineObject38 as InlineObject38
from nylas_python_sdk.models.inline_object39 import InlineObject39 as InlineObject39
from nylas_python_sdk.models.inline_object4 import InlineObject4 as InlineObject4
from nylas_python_sdk.models.inline_object40 import InlineObject40 as InlineObject40
from nylas_python_sdk.models.inline_object41 import InlineObject41 as InlineObject41
from nylas_python_sdk.models.inline_object42 import InlineObject42 as InlineObject42
from nylas_python_sdk.models.inline_object43 import InlineObject43 as InlineObject43
from nylas_python_sdk.models.inline_object44 import InlineObject44 as InlineObject44
from nylas_python_sdk.models.inline_object45 import InlineObject45 as InlineObject45
from nylas_python_sdk.models.inline_object46 import InlineObject46 as InlineObject46
from nylas_python_sdk.models.inline_object47 import InlineObject47 as InlineObject47
from nylas_python_sdk.models.inline_object48 import InlineObject48 as InlineObject48
from nylas_python_sdk.models.inline_object49 import InlineObject49 as InlineObject49
from nylas_python_sdk.models.inline_object5 import InlineObject5 as InlineObject5
from nylas_python_sdk.models.inline_object50 import InlineObject50 as InlineObject50
from nylas_python_sdk.models.inline_object51 import InlineObject51 as InlineObject51
from nylas_python_sdk.models.inline_object51_all_of_data import InlineObject51AllOfData as InlineObject51AllOfData
from nylas_python_sdk.models.inline_object52 import InlineObject52 as InlineObject52
from nylas_python_sdk.models.inline_object52_data_inner import InlineObject52DataInner as InlineObject52DataInner
from nylas_python_sdk.models.inline_object52_data_inner_time_slots_inner import InlineObject52DataInnerTimeSlotsInner as InlineObject52DataInnerTimeSlotsInner
from nylas_python_sdk.models.inline_object53 import InlineObject53 as InlineObject53
from nylas_python_sdk.models.inline_object54 import InlineObject54 as InlineObject54
from nylas_python_sdk.models.inline_object55 import InlineObject55 as InlineObject55
from nylas_python_sdk.models.inline_object56 import InlineObject56 as InlineObject56
from nylas_python_sdk.models.inline_object56_all_of_data import InlineObject56AllOfData as InlineObject56AllOfData
from nylas_python_sdk.models.inline_object57 import InlineObject57 as InlineObject57
from nylas_python_sdk.models.inline_object58 import InlineObject58 as InlineObject58
from nylas_python_sdk.models.inline_object59 import InlineObject59 as InlineObject59
from nylas_python_sdk.models.inline_object5_data_inner import InlineObject5DataInner as InlineObject5DataInner
from nylas_python_sdk.models.inline_object6 import InlineObject6 as InlineObject6
from nylas_python_sdk.models.inline_object60 import InlineObject60 as InlineObject60
from nylas_python_sdk.models.inline_object61 import InlineObject61 as InlineObject61
from nylas_python_sdk.models.inline_object62 import InlineObject62 as InlineObject62
from nylas_python_sdk.models.inline_object63 import InlineObject63 as InlineObject63
from nylas_python_sdk.models.inline_object64 import InlineObject64 as InlineObject64
from nylas_python_sdk.models.inline_object65 import InlineObject65 as InlineObject65
from nylas_python_sdk.models.inline_object65_all_of_data import InlineObject65AllOfData as InlineObject65AllOfData
from nylas_python_sdk.models.inline_object66 import InlineObject66 as InlineObject66
from nylas_python_sdk.models.inline_object66_all_of_data import InlineObject66AllOfData as InlineObject66AllOfData
from nylas_python_sdk.models.inline_object67 import InlineObject67 as InlineObject67
from nylas_python_sdk.models.inline_object68 import InlineObject68 as InlineObject68
from nylas_python_sdk.models.inline_object68_all_of_data import InlineObject68AllOfData as InlineObject68AllOfData
from nylas_python_sdk.models.inline_object68_all_of_data_all_of_errors_inner import InlineObject68AllOfDataAllOfErrorsInner as InlineObject68AllOfDataAllOfErrorsInner
from nylas_python_sdk.models.inline_object69 import InlineObject69 as InlineObject69
from nylas_python_sdk.models.inline_object6_all_of_data import InlineObject6AllOfData as InlineObject6AllOfData
from nylas_python_sdk.models.inline_object7 import InlineObject7 as InlineObject7
from nylas_python_sdk.models.inline_object70 import InlineObject70 as InlineObject70
from nylas_python_sdk.models.inline_object71 import InlineObject71 as InlineObject71
from nylas_python_sdk.models.inline_object71_all_of_data import InlineObject71AllOfData as InlineObject71AllOfData
from nylas_python_sdk.models.inline_object72 import InlineObject72 as InlineObject72
from nylas_python_sdk.models.inline_object73 import InlineObject73 as InlineObject73
from nylas_python_sdk.models.inline_object74 import InlineObject74 as InlineObject74
from nylas_python_sdk.models.inline_object74_all_of_data import InlineObject74AllOfData as InlineObject74AllOfData
from nylas_python_sdk.models.inline_object74_all_of_data_all_of_history_inner import InlineObject74AllOfDataAllOfHistoryInner as InlineObject74AllOfDataAllOfHistoryInner
from nylas_python_sdk.models.inline_object75 import InlineObject75 as InlineObject75
from nylas_python_sdk.models.inline_object75_data import InlineObject75Data as InlineObject75Data
from nylas_python_sdk.models.inline_object76 import InlineObject76 as InlineObject76
from nylas_python_sdk.models.inline_object77 import InlineObject77 as InlineObject77
from nylas_python_sdk.models.inline_object77_error import InlineObject77Error as InlineObject77Error
from nylas_python_sdk.models.inline_object78 import InlineObject78 as InlineObject78
from nylas_python_sdk.models.inline_object79 import InlineObject79 as InlineObject79
from nylas_python_sdk.models.inline_object79_error import InlineObject79Error as InlineObject79Error
from nylas_python_sdk.models.inline_object7_data_inner import InlineObject7DataInner as InlineObject7DataInner
from nylas_python_sdk.models.inline_object8 import InlineObject8 as InlineObject8
from nylas_python_sdk.models.inline_object80 import InlineObject80 as InlineObject80
from nylas_python_sdk.models.inline_object80_data import InlineObject80Data as InlineObject80Data
from nylas_python_sdk.models.inline_object81 import InlineObject81 as InlineObject81
from nylas_python_sdk.models.inline_object81_data import InlineObject81Data as InlineObject81Data
from nylas_python_sdk.models.inline_object82 import InlineObject82 as InlineObject82
from nylas_python_sdk.models.inline_object82_error import InlineObject82Error as InlineObject82Error
from nylas_python_sdk.models.inline_object83 import InlineObject83 as InlineObject83
from nylas_python_sdk.models.inline_object84 import InlineObject84 as InlineObject84
from nylas_python_sdk.models.inline_object84_error import InlineObject84Error as InlineObject84Error
from nylas_python_sdk.models.inline_object85 import InlineObject85 as InlineObject85
from nylas_python_sdk.models.inline_object86 import InlineObject86 as InlineObject86
from nylas_python_sdk.models.inline_object86_error import InlineObject86Error as InlineObject86Error
from nylas_python_sdk.models.inline_object87 import InlineObject87 as InlineObject87
from nylas_python_sdk.models.inline_object87_all_of_data_inner import InlineObject87AllOfDataInner as InlineObject87AllOfDataInner
from nylas_python_sdk.models.inline_object88 import InlineObject88 as InlineObject88
from nylas_python_sdk.models.inline_object89 import InlineObject89 as InlineObject89
from nylas_python_sdk.models.inline_object89_data_inner import InlineObject89DataInner as InlineObject89DataInner
from nylas_python_sdk.models.inline_object89_data_inner_event import InlineObject89DataInnerEvent as InlineObject89DataInnerEvent
from nylas_python_sdk.models.inline_object8_error import InlineObject8Error as InlineObject8Error
from nylas_python_sdk.models.inline_object9 import InlineObject9 as InlineObject9
from nylas_python_sdk.models.inline_object90 import InlineObject90 as InlineObject90
from nylas_python_sdk.models.inline_object91 import InlineObject91 as InlineObject91
from nylas_python_sdk.models.inline_object92 import InlineObject92 as InlineObject92
from nylas_python_sdk.models.inline_object93 import InlineObject93 as InlineObject93
from nylas_python_sdk.models.inline_object93_all_of_data import InlineObject93AllOfData as InlineObject93AllOfData
from nylas_python_sdk.models.inline_object94 import InlineObject94 as InlineObject94
from nylas_python_sdk.models.inline_object95 import InlineObject95 as InlineObject95
from nylas_python_sdk.models.inline_object96 import InlineObject96 as InlineObject96
from nylas_python_sdk.models.inline_object97 import InlineObject97 as InlineObject97
from nylas_python_sdk.models.inline_object98 import InlineObject98 as InlineObject98
from nylas_python_sdk.models.inline_object98_all_of_data import InlineObject98AllOfData as InlineObject98AllOfData
from nylas_python_sdk.models.inline_object9_error import InlineObject9Error as InlineObject9Error
from nylas_python_sdk.models.ios_callbackw_settings import IosCallbackwSettings as IosCallbackwSettings
from nylas_python_sdk.models.ios_callbackw_settings_settings import IosCallbackwSettingsSettings as IosCallbackwSettingsSettings
from nylas_python_sdk.models.js_callbackw_settings import JsCallbackwSettings as JsCallbackwSettings
from nylas_python_sdk.models.js_callbackw_settings_settings import JsCallbackwSettingsSettings as JsCallbackwSettingsSettings
from nylas_python_sdk.models.list_domains200_response import ListDomains200Response as ListDomains200Response
from nylas_python_sdk.models.list_iam_credentials200_response import ListIamCredentials200Response as ListIamCredentials200Response
from nylas_python_sdk.models.list_iam_principals200_response import ListIamPrincipals200Response as ListIamPrincipals200Response
from nylas_python_sdk.models.list_item_object import ListItemObject as ListItemObject
from nylas_python_sdk.models.list_list_items200_response import ListListItems200Response as ListListItems200Response
from nylas_python_sdk.models.list_lists200_response import ListLists200Response as ListLists200Response
from nylas_python_sdk.models.list_object import ListObject as ListObject
from nylas_python_sdk.models.list_policies200_response import ListPolicies200Response as ListPolicies200Response
from nylas_python_sdk.models.list_rule_evaluations200_response import ListRuleEvaluations200Response as ListRuleEvaluations200Response
from nylas_python_sdk.models.list_rules200_response import ListRules200Response as ListRules200Response
from nylas_python_sdk.models.list_rules200_response_data import ListRules200ResponseData as ListRules200ResponseData
from nylas_python_sdk.models.list_send_alert_rules200_response import ListSendAlertRules200Response as ListSendAlertRules200Response
from nylas_python_sdk.models.list_send_events200_response import ListSendEvents200Response as ListSendEvents200Response
from nylas_python_sdk.models.list_tracking_events200_response import ListTrackingEvents200Response as ListTrackingEvents200Response
from nylas_python_sdk.models.location_inner import LocationInner as LocationInner
from nylas_python_sdk.models.manually_assign_workspace200_response import ManuallyAssignWorkspace200Response as ManuallyAssignWorkspace200Response
from nylas_python_sdk.models.manually_assign_workspace200_response_data import ManuallyAssignWorkspace200ResponseData as ManuallyAssignWorkspace200ResponseData
from nylas_python_sdk.models.manually_assign_workspace_request import ManuallyAssignWorkspaceRequest as ManuallyAssignWorkspaceRequest
from nylas_python_sdk.models.meeting_settings import MeetingSettings as MeetingSettings
from nylas_python_sdk.models.meeting_settings_all_of_transcription_settings import MeetingSettingsAllOfTranscriptionSettings as MeetingSettingsAllOfTranscriptionSettings
from nylas_python_sdk.models.meeting_settings_common import MeetingSettingsCommon as MeetingSettingsCommon
from nylas_python_sdk.models.meeting_settings_common_action_items_settings import MeetingSettingsCommonActionItemsSettings as MeetingSettingsCommonActionItemsSettings
from nylas_python_sdk.models.meeting_settings_common_summary_settings import MeetingSettingsCommonSummarySettings as MeetingSettingsCommonSummarySettings
from nylas_python_sdk.models.message import Message as Message
from nylas_python_sdk.models.message_header import MessageHeader as MessageHeader
from nylas_python_sdk.models.message_junk_reason import MessageJunkReason as MessageJunkReason
from nylas_python_sdk.models.message_junk_reason_spam_detection import MessageJunkReasonSpamDetection as MessageJunkReasonSpamDetection
from nylas_python_sdk.models.message_junk_reason_spam_detection_symbols_inner import MessageJunkReasonSpamDetectionSymbolsInner as MessageJunkReasonSpamDetectionSymbolsInner
from nylas_python_sdk.models.message_participant import MessageParticipant as MessageParticipant
from nylas_python_sdk.models.message_participant_response import MessageParticipantResponse as MessageParticipantResponse
from nylas_python_sdk.models.message_send_response import MessageSendResponse as MessageSendResponse
from nylas_python_sdk.models.message_tracking_options import MessageTrackingOptions as MessageTrackingOptions
from nylas_python_sdk.models.message_update_payload import MessageUpdatePayload as MessageUpdatePayload
from nylas_python_sdk.models.messages import Messages as Messages
from nylas_python_sdk.models.microsoft import Microsoft as Microsoft
from nylas_python_sdk.models.microsoft_bulk_auth import MicrosoftBulkAuth as MicrosoftBulkAuth
from nylas_python_sdk.models.microsoft_bulk_auth_settings import MicrosoftBulkAuthSettings as MicrosoftBulkAuthSettings
from nylas_python_sdk.models.microsoft_settings import MicrosoftSettings as MicrosoftSettings
from nylas_python_sdk.models.microsoft_teams import MicrosoftTeams as MicrosoftTeams
from nylas_python_sdk.models.microsoft_teams_details import MicrosoftTeamsDetails as MicrosoftTeamsDetails
from nylas_python_sdk.models.migration_get_jobs200_response import MigrationGetJobs200Response as MigrationGetJobs200Response
from nylas_python_sdk.models.migration_import_v2_app200_response import MigrationImportV2App200Response as MigrationImportV2App200Response
from nylas_python_sdk.models.migration_job import MigrationJob as MigrationJob
from nylas_python_sdk.models.migration_link_v2v3_apps200_response import MigrationLinkV2v3Apps200Response as MigrationLinkV2v3Apps200Response
from nylas_python_sdk.models.migration_snapshot_batch_clone200_response import MigrationSnapshotBatchClone200Response as MigrationSnapshotBatchClone200Response
from nylas_python_sdk.models.migration_snapshot_batch_clone200_response_data import MigrationSnapshotBatchClone200ResponseData as MigrationSnapshotBatchClone200ResponseData
from nylas_python_sdk.models.migration_snapshot_batch_clone_request import MigrationSnapshotBatchCloneRequest as MigrationSnapshotBatchCloneRequest
from nylas_python_sdk.models.model400 import Model400 as Model400
from nylas_python_sdk.models.model400_error import Model400Error as Model400Error
from nylas_python_sdk.models.model401 import Model401 as Model401
from nylas_python_sdk.models.model401_error import Model401Error as Model401Error
from nylas_python_sdk.models.model403 import Model403 as Model403
from nylas_python_sdk.models.model403_error import Model403Error as Model403Error
from nylas_python_sdk.models.model404 import Model404 as Model404
from nylas_python_sdk.models.model404_error import Model404Error as Model404Error
from nylas_python_sdk.models.notetaker import Notetaker as Notetaker
from nylas_python_sdk.models.notetaker_history_event import NotetakerHistoryEvent as NotetakerHistoryEvent
from nylas_python_sdk.models.notetaker_history_event_data import NotetakerHistoryEventData as NotetakerHistoryEventData
from nylas_python_sdk.models.notetaker_history_event_data_event import NotetakerHistoryEventDataEvent as NotetakerHistoryEventDataEvent
from nylas_python_sdk.models.notetaker_history_event_data_media import NotetakerHistoryEventDataMedia as NotetakerHistoryEventDataMedia
from nylas_python_sdk.models.notetaker_media import NotetakerMedia as NotetakerMedia
from nylas_python_sdk.models.notetaker_media_action_items import NotetakerMediaActionItems as NotetakerMediaActionItems
from nylas_python_sdk.models.notetaker_media_recording import NotetakerMediaRecording as NotetakerMediaRecording
from nylas_python_sdk.models.notetaker_media_summary import NotetakerMediaSummary as NotetakerMediaSummary
from nylas_python_sdk.models.notetaker_media_thumbnail import NotetakerMediaThumbnail as NotetakerMediaThumbnail
from nylas_python_sdk.models.notetaker_media_transcript import NotetakerMediaTranscript as NotetakerMediaTranscript
from nylas_python_sdk.models.notetaker_settings import NotetakerSettings as NotetakerSettings
from nylas_python_sdk.models.notetaker_settings_action_items_settings import NotetakerSettingsActionItemsSettings as NotetakerSettingsActionItemsSettings
from nylas_python_sdk.models.notetaker_settings_summary_settings import NotetakerSettingsSummarySettings as NotetakerSettingsSummarySettings
from nylas_python_sdk.models.notetaker_settings_transcription_settings import NotetakerSettingsTranscriptionSettings as NotetakerSettingsTranscriptionSettings
from nylas_python_sdk.models.notetakers import Notetakers as Notetakers
from nylas_python_sdk.models.nylas_agent_account import NylasAgentAccount as NylasAgentAccount
from nylas_python_sdk.models.nylas_agent_account1 import NylasAgentAccount1 as NylasAgentAccount1
from nylas_python_sdk.models.nylas_agent_account1_settings import NylasAgentAccount1Settings as NylasAgentAccount1Settings
from nylas_python_sdk.models.on_join_message import OnJoinMessage as OnJoinMessage
from nylas_python_sdk.models.on_participant_join_message import OnParticipantJoinMessage as OnParticipantJoinMessage
from nylas_python_sdk.models.organizer import Organizer as Organizer
from nylas_python_sdk.models.overrides_inner import OverridesInner as OverridesInner
from nylas_python_sdk.models.patch_bookings_id_request import PatchBookingsIdRequest as PatchBookingsIdRequest
from nylas_python_sdk.models.patch_credential_by_id_request import PatchCredentialByIdRequest as PatchCredentialByIdRequest
from nylas_python_sdk.models.patch_grant_by_id_request import PatchGrantByIdRequest as PatchGrantByIdRequest
from nylas_python_sdk.models.policy_object import PolicyObject as PolicyObject
from nylas_python_sdk.models.policy_object_limits import PolicyObjectLimits as PolicyObjectLimits
from nylas_python_sdk.models.policy_object_spam_detection import PolicyObjectSpamDetection as PolicyObjectSpamDetection
from nylas_python_sdk.models.post_availability_request import PostAvailabilityRequest as PostAvailabilityRequest
from nylas_python_sdk.models.post_availability_request_participants_inner import PostAvailabilityRequestParticipantsInner as PostAvailabilityRequestParticipantsInner
from nylas_python_sdk.models.post_configurations_request import PostConfigurationsRequest as PostConfigurationsRequest
from nylas_python_sdk.models.post_contact_request import PostContactRequest as PostContactRequest
from nylas_python_sdk.models.post_draft_request_draft import PostDraftRequestDraft as PostDraftRequestDraft
from nylas_python_sdk.models.post_sessions_request import PostSessionsRequest as PostSessionsRequest
from nylas_python_sdk.models.post_signature_request import PostSignatureRequest as PostSignatureRequest
from nylas_python_sdk.models.principal import Principal as Principal
from nylas_python_sdk.models.principal_create import PrincipalCreate as PrincipalCreate
from nylas_python_sdk.models.principal_update import PrincipalUpdate as PrincipalUpdate
from nylas_python_sdk.models.properties_notetaker_settings import PropertiesNotetakerSettings as PropertiesNotetakerSettings
from nylas_python_sdk.models.pubsub_input_payload import PubsubInputPayload as PubsubInputPayload
from nylas_python_sdk.models.put_calendars_id_request import PutCalendarsIdRequest as PutCalendarsIdRequest
from nylas_python_sdk.models.put_configurations_id_request import PutConfigurationsIdRequest as PutConfigurationsIdRequest
from nylas_python_sdk.models.put_contact_request import PutContactRequest as PutContactRequest
from nylas_python_sdk.models.put_drafts_id_request_draft import PutDraftsIdRequestDraft as PutDraftsIdRequestDraft
from nylas_python_sdk.models.put_grant_setting_request import PutGrantSettingRequest as PutGrantSettingRequest
from nylas_python_sdk.models.put_group_event_request import PutGroupEventRequest as PutGroupEventRequest
from nylas_python_sdk.models.put_group_event_request_conferencing import PutGroupEventRequestConferencing as PutGroupEventRequestConferencing
from nylas_python_sdk.models.put_pubsub_by_id_request import PutPubsubByIdRequest as PutPubsubByIdRequest
from nylas_python_sdk.models.put_signature_request import PutSignatureRequest as PutSignatureRequest
from nylas_python_sdk.models.put_sns_by_id_request import PutSnsByIdRequest as PutSnsByIdRequest
from nylas_python_sdk.models.rate_status import RateStatus as RateStatus
from nylas_python_sdk.models.rate_tile import RateTile as RateTile
from nylas_python_sdk.models.redirect_uri_object import RedirectURIObject as RedirectURIObject
from nylas_python_sdk.models.refresh_access_token import RefreshAccessToken as RefreshAccessToken
from nylas_python_sdk.models.refresh_token import RefreshToken as RefreshToken
from nylas_python_sdk.models.refresh_token_settings import RefreshTokenSettings as RefreshTokenSettings
from nylas_python_sdk.models.remove_list_items_request import RemoveListItemsRequest as RemoveListItemsRequest
from nylas_python_sdk.models.render_app_level_template_request import RenderAppLevelTemplateRequest as RenderAppLevelTemplateRequest
from nylas_python_sdk.models.render_template_html_request import RenderTemplateHtmlRequest as RenderTemplateHtmlRequest
from nylas_python_sdk.models.resource import Resource as Resource
from nylas_python_sdk.models.resource_binding import ResourceBinding as ResourceBinding
from nylas_python_sdk.models.rule_object import RuleObject as RuleObject
from nylas_python_sdk.models.rule_object_actions_inner import RuleObjectActionsInner as RuleObjectActionsInner
from nylas_python_sdk.models.rule_object_match import RuleObjectMatch as RuleObjectMatch
from nylas_python_sdk.models.rule_object_match_conditions_inner import RuleObjectMatchConditionsInner as RuleObjectMatchConditionsInner
from nylas_python_sdk.models.rule_object_match_conditions_inner_value import RuleObjectMatchConditionsInnerValue as RuleObjectMatchConditionsInnerValue
from nylas_python_sdk.models.schedules import Schedules as Schedules
from nylas_python_sdk.models.schedules_status import SchedulesStatus as SchedulesStatus
from nylas_python_sdk.models.send_breakdown import SendBreakdown as SendBreakdown
from nylas_python_sdk.models.send_breakdown_rows_inner import SendBreakdownRowsInner as SendBreakdownRowsInner
from nylas_python_sdk.models.send_event import SendEvent as SendEvent
from nylas_python_sdk.models.send_finding import SendFinding as SendFinding
from nylas_python_sdk.models.send_finding_evidence import SendFindingEvidence as SendFindingEvidence
from nylas_python_sdk.models.send_message import SendMessage as SendMessage
from nylas_python_sdk.models.send_message_message import SendMessageMessage as SendMessageMessage
from nylas_python_sdk.models.send_message_recipients_inner import SendMessageRecipientsInner as SendMessageRecipientsInner
from nylas_python_sdk.models.send_message_recipients_inner_events_inner import SendMessageRecipientsInnerEventsInner as SendMessageRecipientsInnerEventsInner
from nylas_python_sdk.models.send_message_request import SendMessageRequest as SendMessageRequest
from nylas_python_sdk.models.send_message_request1_message import SendMessageRequest1Message as SendMessageRequest1Message
from nylas_python_sdk.models.send_message_request_attachments_inner import SendMessageRequestAttachmentsInner as SendMessageRequestAttachmentsInner
from nylas_python_sdk.models.send_message_request_bcc_inner import SendMessageRequestBccInner as SendMessageRequestBccInner
from nylas_python_sdk.models.send_message_request_cc_inner import SendMessageRequestCcInner as SendMessageRequestCcInner
from nylas_python_sdk.models.send_message_request_custom_headers_inner import SendMessageRequestCustomHeadersInner as SendMessageRequestCustomHeadersInner
from nylas_python_sdk.models.send_message_request_from_inner import SendMessageRequestFromInner as SendMessageRequestFromInner
from nylas_python_sdk.models.send_message_request_reply_to_inner import SendMessageRequestReplyToInner as SendMessageRequestReplyToInner
from nylas_python_sdk.models.send_message_request_template import SendMessageRequestTemplate as SendMessageRequestTemplate
from nylas_python_sdk.models.send_message_request_to_inner import SendMessageRequestToInner as SendMessageRequestToInner
from nylas_python_sdk.models.send_message_request_tracking_options import SendMessageRequestTrackingOptions as SendMessageRequestTrackingOptions
from nylas_python_sdk.models.send_summary import SendSummary as SendSummary
from nylas_python_sdk.models.send_summary_health import SendSummaryHealth as SendSummaryHealth
from nylas_python_sdk.models.send_summary_metrics import SendSummaryMetrics as SendSummaryMetrics
from nylas_python_sdk.models.send_summary_metrics_bounce_rate import SendSummaryMetricsBounceRate as SendSummaryMetricsBounceRate
from nylas_python_sdk.models.send_summary_metrics_complaint_rate import SendSummaryMetricsComplaintRate as SendSummaryMetricsComplaintRate
from nylas_python_sdk.models.send_summary_metrics_delivery_rate import SendSummaryMetricsDeliveryRate as SendSummaryMetricsDeliveryRate
from nylas_python_sdk.models.send_test_event_input import SendTestEventInput as SendTestEventInput
from nylas_python_sdk.models.send_timeseries import SendTimeseries as SendTimeseries
from nylas_python_sdk.models.send_timeseries_buckets_inner import SendTimeseriesBucketsInner as SendTimeseriesBucketsInner
from nylas_python_sdk.models.send_transactional_email200_response import SendTransactionalEmail200Response as SendTransactionalEmail200Response
from nylas_python_sdk.models.send_transactional_email_request import SendTransactionalEmailRequest as SendTransactionalEmailRequest
from nylas_python_sdk.models.send_transactional_email_request1_message import SendTransactionalEmailRequest1Message as SendTransactionalEmailRequest1Message
from nylas_python_sdk.models.send_transactional_email_request_bcc_inner import SendTransactionalEmailRequestBccInner as SendTransactionalEmailRequestBccInner
from nylas_python_sdk.models.send_transactional_email_request_from import SendTransactionalEmailRequestFrom as SendTransactionalEmailRequestFrom
from nylas_python_sdk.models.send_transactional_email_request_template import SendTransactionalEmailRequestTemplate as SendTransactionalEmailRequestTemplate
from nylas_python_sdk.models.send_transactional_email_request_tracking_options import SendTransactionalEmailRequestTrackingOptions as SendTransactionalEmailRequestTrackingOptions
from nylas_python_sdk.models.service_account import ServiceAccount as ServiceAccount
from nylas_python_sdk.models.signature import Signature as Signature
from nylas_python_sdk.models.skype_for_business import SkypeForBusiness as SkypeForBusiness
from nylas_python_sdk.models.skype_for_business_details import SkypeForBusinessDetails as SkypeForBusinessDetails
from nylas_python_sdk.models.skype_for_consumer import SkypeForConsumer as SkypeForConsumer
from nylas_python_sdk.models.skype_for_consumer_details import SkypeForConsumerDetails as SkypeForConsumerDetails
from nylas_python_sdk.models.smart_compose import SmartCompose as SmartCompose
from nylas_python_sdk.models.smart_compose_suggestion import SmartComposeSuggestion as SmartComposeSuggestion
from nylas_python_sdk.models.standalone_notetaker import StandaloneNotetaker as StandaloneNotetaker
from nylas_python_sdk.models.standalone_notetaker_history_event import StandaloneNotetakerHistoryEvent as StandaloneNotetakerHistoryEvent
from nylas_python_sdk.models.standalone_notetaker_history_event_data import StandaloneNotetakerHistoryEventData as StandaloneNotetakerHistoryEventData
from nylas_python_sdk.models.standard_configuration import StandardConfiguration as StandardConfiguration
from nylas_python_sdk.models.standard_configuration1 import StandardConfiguration1 as StandardConfiguration1
from nylas_python_sdk.models.standard_configuration1_all_of_data import StandardConfiguration1AllOfData as StandardConfiguration1AllOfData
from nylas_python_sdk.models.standard_configuration_availability import StandardConfigurationAvailability as StandardConfigurationAvailability
from nylas_python_sdk.models.standard_configuration_availability_availability_rules import StandardConfigurationAvailabilityAvailabilityRules as StandardConfigurationAvailabilityAvailabilityRules
from nylas_python_sdk.models.standard_configuration_availability_availability_rules_buffer import StandardConfigurationAvailabilityAvailabilityRulesBuffer as StandardConfigurationAvailabilityAvailabilityRulesBuffer
from nylas_python_sdk.models.standard_configuration_event_booking import StandardConfigurationEventBooking as StandardConfigurationEventBooking
from nylas_python_sdk.models.standard_configuration_event_booking_reminders_inner import StandardConfigurationEventBookingRemindersInner as StandardConfigurationEventBookingRemindersInner
from nylas_python_sdk.models.standard_configuration_participants_inner import StandardConfigurationParticipantsInner as StandardConfigurationParticipantsInner
from nylas_python_sdk.models.standard_configuration_participants_inner_availability import StandardConfigurationParticipantsInnerAvailability as StandardConfigurationParticipantsInnerAvailability
from nylas_python_sdk.models.standard_configuration_participants_inner_availability_open_hours_inner import StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner as StandardConfigurationParticipantsInnerAvailabilityOpenHoursInner
from nylas_python_sdk.models.standard_configuration_participants_inner_booking import StandardConfigurationParticipantsInnerBooking as StandardConfigurationParticipantsInnerBooking
from nylas_python_sdk.models.standard_configuration_scheduler import StandardConfigurationScheduler as StandardConfigurationScheduler
from nylas_python_sdk.models.standard_configuration_scheduler_additional_fields import StandardConfigurationSchedulerAdditionalFields as StandardConfigurationSchedulerAdditionalFields
from nylas_python_sdk.models.standard_configuration_scheduler_additional_fields_example_field import StandardConfigurationSchedulerAdditionalFieldsExampleField as StandardConfigurationSchedulerAdditionalFieldsExampleField
from nylas_python_sdk.models.standard_configuration_scheduler_email_template import StandardConfigurationSchedulerEmailTemplate as StandardConfigurationSchedulerEmailTemplate
from nylas_python_sdk.models.standard_configuration_scheduler_email_template_booking_confirmed import StandardConfigurationSchedulerEmailTemplateBookingConfirmed as StandardConfigurationSchedulerEmailTemplateBookingConfirmed
from nylas_python_sdk.models.teams_for_business import TeamsForBusiness as TeamsForBusiness
from nylas_python_sdk.models.teams_for_business_details import TeamsForBusinessDetails as TeamsForBusinessDetails
from nylas_python_sdk.models.template import Template as Template
from nylas_python_sdk.models.thread import Thread as Thread
from nylas_python_sdk.models.thread_participants_inner import ThreadParticipantsInner as ThreadParticipantsInner
from nylas_python_sdk.models.time_slot import TimeSlot as TimeSlot
from nylas_python_sdk.models.tracking_breakdown import TrackingBreakdown as TrackingBreakdown
from nylas_python_sdk.models.tracking_breakdown_rows_inner import TrackingBreakdownRowsInner as TrackingBreakdownRowsInner
from nylas_python_sdk.models.tracking_event import TrackingEvent as TrackingEvent
from nylas_python_sdk.models.tracking_message import TrackingMessage as TrackingMessage
from nylas_python_sdk.models.tracking_message_clicks import TrackingMessageClicks as TrackingMessageClicks
from nylas_python_sdk.models.tracking_message_clicks_links_inner import TrackingMessageClicksLinksInner as TrackingMessageClicksLinksInner
from nylas_python_sdk.models.tracking_message_events_inner import TrackingMessageEventsInner as TrackingMessageEventsInner
from nylas_python_sdk.models.tracking_message_opens import TrackingMessageOpens as TrackingMessageOpens
from nylas_python_sdk.models.tracking_message_tracking import TrackingMessageTracking as TrackingMessageTracking
from nylas_python_sdk.models.tracking_summary import TrackingSummary as TrackingSummary
from nylas_python_sdk.models.tracking_summary_metrics import TrackingSummaryMetrics as TrackingSummaryMetrics
from nylas_python_sdk.models.tracking_timeseries import TrackingTimeseries as TrackingTimeseries
from nylas_python_sdk.models.tracking_timeseries_buckets_inner import TrackingTimeseriesBucketsInner as TrackingTimeseriesBucketsInner
from nylas_python_sdk.models.transactional_send_message import TransactionalSendMessage as TransactionalSendMessage
from nylas_python_sdk.models.transactional_send_message_template import TransactionalSendMessageTemplate as TransactionalSendMessageTemplate
from nylas_python_sdk.models.transactional_send_message_tracking_options import TransactionalSendMessageTrackingOptions as TransactionalSendMessageTrackingOptions
from nylas_python_sdk.models.translate_v2id_to_provider_id200_response import TranslateV2idToProviderId200Response as TranslateV2idToProviderId200Response
from nylas_python_sdk.models.translate_v2id_to_provider_id_request import TranslateV2idToProviderIdRequest as TranslateV2idToProviderIdRequest
from nylas_python_sdk.models.translate_v2v3_id import TranslateV2v3Id as TranslateV2v3Id
from nylas_python_sdk.models.translate_v2v3_id_translations_inner import TranslateV2v3IdTranslationsInner as TranslateV2v3IdTranslationsInner
from nylas_python_sdk.models.update_app_level_template_request import UpdateAppLevelTemplateRequest as UpdateAppLevelTemplateRequest
from nylas_python_sdk.models.update_connector_by_provider_request import UpdateConnectorByProviderRequest as UpdateConnectorByProviderRequest
from nylas_python_sdk.models.update_domain200_response import UpdateDomain200Response as UpdateDomain200Response
from nylas_python_sdk.models.update_domain200_response_data import UpdateDomain200ResponseData as UpdateDomain200ResponseData
from nylas_python_sdk.models.update_domain_request import UpdateDomainRequest as UpdateDomainRequest
from nylas_python_sdk.models.update_folder import UpdateFolder as UpdateFolder
from nylas_python_sdk.models.update_list_request import UpdateListRequest as UpdateListRequest
from nylas_python_sdk.models.update_notetaker_config_request import UpdateNotetakerConfigRequest as UpdateNotetakerConfigRequest
from nylas_python_sdk.models.update_notetaker_request import UpdateNotetakerRequest as UpdateNotetakerRequest
from nylas_python_sdk.models.update_policy_request import UpdatePolicyRequest as UpdatePolicyRequest
from nylas_python_sdk.models.update_policy_request_limits import UpdatePolicyRequestLimits as UpdatePolicyRequestLimits
from nylas_python_sdk.models.update_policy_request_spam_detection import UpdatePolicyRequestSpamDetection as UpdatePolicyRequestSpamDetection
from nylas_python_sdk.models.update_rule_request import UpdateRuleRequest as UpdateRuleRequest
from nylas_python_sdk.models.update_rule_request_actions_inner import UpdateRuleRequestActionsInner as UpdateRuleRequestActionsInner
from nylas_python_sdk.models.update_rule_request_match import UpdateRuleRequestMatch as UpdateRuleRequestMatch
from nylas_python_sdk.models.update_rule_request_match_conditions_inner import UpdateRuleRequestMatchConditionsInner as UpdateRuleRequestMatchConditionsInner
from nylas_python_sdk.models.update_rule_request_match_conditions_inner_value import UpdateRuleRequestMatchConditionsInnerValue as UpdateRuleRequestMatchConditionsInnerValue
from nylas_python_sdk.models.update_thread_payload import UpdateThreadPayload as UpdateThreadPayload
from nylas_python_sdk.models.update_workflow_request import UpdateWorkflowRequest as UpdateWorkflowRequest
from nylas_python_sdk.models.update_workspace_request import UpdateWorkspaceRequest as UpdateWorkspaceRequest
from nylas_python_sdk.models.validate_time_slot_request import ValidateTimeSlotRequest as ValidateTimeSlotRequest
from nylas_python_sdk.models.verify_domain200_response import VerifyDomain200Response as VerifyDomain200Response
from nylas_python_sdk.models.video_output import VideoOutput as VideoOutput
from nylas_python_sdk.models.virtual_calendar import VirtualCalendar as VirtualCalendar
from nylas_python_sdk.models.virtual_calendar_settings import VirtualCalendarSettings as VirtualCalendarSettings
from nylas_python_sdk.models.virtual_calendars import VirtualCalendars as VirtualCalendars
from nylas_python_sdk.models.web_desktop_callback_no_settings import WebDesktopCallbackNoSettings as WebDesktopCallbackNoSettings
from nylas_python_sdk.models.web_ex import WebEx as WebEx
from nylas_python_sdk.models.web_ex_details import WebExDetails as WebExDetails
from nylas_python_sdk.models.window import Window as Window
from nylas_python_sdk.models.workflow import Workflow as Workflow
from nylas_python_sdk.models.workflow_from import WorkflowFrom as WorkflowFrom
from nylas_python_sdk.models.workspace_object import WorkspaceObject as WorkspaceObject
from nylas_python_sdk.models.yahoo import Yahoo as Yahoo
from nylas_python_sdk.models.yahoo_settings import YahooSettings as YahooSettings
from nylas_python_sdk.models.zoom import Zoom as Zoom
from nylas_python_sdk.models.zoom_meeting import ZoomMeeting as ZoomMeeting
from nylas_python_sdk.models.zoom_meeting_details import ZoomMeetingDetails as ZoomMeetingDetails
from nylas_python_sdk.models.zoom_meetings import ZoomMeetings as ZoomMeetings
from nylas_python_sdk.models.zoom_meetings_settings import ZoomMeetingsSettings as ZoomMeetingsSettings
from nylas_python_sdk.models.zoom_settings import ZoomSettings as ZoomSettings

