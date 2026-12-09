"""
    Nylas API

    The Nylas API is designed using the [REST](https://en.wikipedia.org/wiki/Representational_State_Transfer) ideology to provide simple and predictable URIs to access and modify objects. Requests support [standard HTTP methods](https://www.w3.org/Protocols/rfc2616/rfc2616-sec9.html) like `GET`, `PUT`, `POST`, and `DELETE`, and [standard status codes](https://www.w3.org/Protocols/rfc2616/rfc2616-sec10.html). Response bodies are always UTF-8 encoded JSON objects, unless explicitly documented otherwise.  You can use the [Nylas Postman collection](https://www.postman.com/trynylas/workspace/nylas-api/overview) to quickly start using the Nylas APIs. For more information, check out the [Nylas Postman collection documentation](/docs/v3/api-references/postman/).  [<img src=\"https://run.pstmn.io/button.svg\" alt=\"Run In Postman\" style=\"width: 128px; height: 32px;\">](https://god.gw.postman.com/run-collection/21157315-b864762a-ddbb-4e08-bcc5-e87bb51a825a?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D21157315-b864762a-ddbb-4e08-bcc5-e87bb51a825a%26entityType%3Dcollection%26workspaceId%3De36cf1fc-a749-494d-9c8c-f3c28f18c342#?env%5Bv3%20Environment%5D=W3sia2V5IjoiYmFzZVVybCIsInZhbHVlIjoiaHR0cHM6Ly9hcGkudXMubnlsYXMuY29tIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik55bGFzIEFQSSBiYXNlIFVSTC4gVXNlIGh0dHBzOi8vYXBpLmV1Lm55bGFzLmNvbSBmb3IgdGhlIEVVIHJlZ2lvbi4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImJlYXJlclRva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJZb3VyIE55bGFzIEFQSSBrZXkgZnJvbSB0aGUgRGFzaGJvYXJkIChodHRwczovL2Rhc2hib2FyZC5ueWxhcy5jb20pLiBVc2VkIGZvciBhbGwgYXV0aGVudGljYXRlZCByZXF1ZXN0cy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImdyYW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiVGhlIGdyYW50IElEIHJlcHJlc2VudGluZyBhbiBlbmQgdXNlcidzIGNvbm5lY3RlZCBhY2NvdW50LiBSZXF1aXJlZCBmb3IgRUNDICYgU2NoZWR1bGVyIGNvbGxlY3Rpb25zLiBGaW5kIHRoaXMgaW4gdGhlIERhc2hib2FyZCB1bmRlciBHcmFudHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhY2Nlc3NfdG9rZW4iLCJ2YWx1ZSI6IiIsInR5cGUiOiJzZWNyZXQiLCJkZXNjcmlwdGlvbiI6IkEgdXNlci1sZXZlbCBhY2Nlc3MgdG9rZW4gcmV0dXJuZWQgZnJvbSB0aGUgT0F1dGggZmxvdy4gQWx0ZXJuYXRpdmUgdG8gdXNpbmcgQVBJIGtleSArIGdyYW50X2lkIGZvciBwZXItdXNlciBhdXRoLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBwbGljYXRpb25faWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJZb3VyIE55bGFzIGFwcGxpY2F0aW9uIElELiBBdXRvLXNldCBieSB0aGUgJ1ZlcmlmeSBBUEkga2V5JyByZXF1ZXN0IGluIHRoZSBBZG1pbiBjb2xsZWN0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoicHJvdmlkZXIiLCJ2YWx1ZSI6Imdvb2dsZSIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJBdXRoIHByb3ZpZGVyIGZvciBjb25uZWN0b3Igb3BlcmF0aW9uczogZ29vZ2xlLCBtaWNyb3NvZnQsIGltYXAsIG9yIHZpcnR1YWwtY2FsZW5kYXIuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJjYWxsYmFja19pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlJlZGlyZWN0IFVSSSBJRC4gU2V0IGFmdGVyIGNyZWF0aW5nIGEgY2FsbGJhY2sgVVJJIGluIHRoZSBBZG1pbiBjb2xsZWN0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY3JlZGVudGlhbF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkNvbm5lY3RvciBjcmVkZW50aWFsIElEIGZvciBzZXJ2aWNlIGFjY291bnRzIG9yIGFwcCBwYXNzd29yZHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3ZWJob29rX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiV2ViaG9vayBkZXN0aW5hdGlvbiBJRC4gU2V0IGFmdGVyIGNyZWF0aW5nIGEgd2ViaG9vay4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNoYW5uZWxfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJQdWIvU3ViIGNoYW5uZWwgSUQuIFNldCBhZnRlciBjcmVhdGluZyBhIGNoYW5uZWwuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3b3Jrc3BhY2VfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJXb3Jrc3BhY2UgSUQgZm9yIGdyYW50IGdyb3VwaW5nICYgb3JnYW5pemF0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBpX2tleV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkFQSSBrZXkgcmVzb3VyY2UgSUQgKG5vdCB0aGUga2V5IGl0c2VsZikuIFVzZWQgZm9yIG1hbmFnaW5nIEFQSSBrZXlzIHZpYSB0aGUgQWRtaW4gQVBJLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibnlsYXNfY2xpZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiWW91ciBOeWxhcyBhcHBsaWNhdGlvbidzIGNsaWVudCBJRC4gVXNlZCBpbiBob3N0ZWQgT0F1dGggYXV0aG9yaXphdGlvbiBVUkxzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibnlsYXNfY2xpZW50X3NlY3JldCIsInZhbHVlIjoiIiwidHlwZSI6InNlY3JldCIsImRlc2NyaXB0aW9uIjoiWW91ciBOeWxhcyBhcHBsaWNhdGlvbidzIGNsaWVudCBzZWNyZXQuIFVzZWQgaW4gdGhlIE9BdXRoIHRva2VuIGV4Y2hhbmdlIHN0ZXAuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJyZWRpcmVjdF91cmkiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJPQXV0aCBjYWxsYmFjayBVUkwgcmVnaXN0ZXJlZCB3aXRoIHlvdXIgTnlsYXMgYXBwbGljYXRpb24uIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJyZXNwb25zZV90eXBlIiwidmFsdWUiOiJjb2RlIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik9BdXRoIHJlc3BvbnNlIHR5cGUuIFVzZSAnY29kZScgZm9yIHNlcnZlci1zaWRlIGF1dGggKHJlY29tbWVuZGVkKSBvciAndG9rZW4nIGZvciBjbGllbnQtc2lkZS4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNvZGUiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJBdXRob3JpemF0aW9uIGNvZGUgcmV0dXJuZWQgZnJvbSBob3N0ZWQgT0F1dGguIFVzZWQgdG8gZXhjaGFuZ2UgZm9yIGFuIGFjY2VzcyB0b2tlbi4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImlkX3Rva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiSUQgdG9rZW4gZm9yIGN1c3RvbSBhdXRoZW50aWNhdGlvbiBmbG93cy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImVtYWlsIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRW1haWwgYWRkcmVzcyB1c2VkIGFzIGxvZ2luX2hpbnQgaW4gT0F1dGggZmxvd3MuIFByZS1maWxscyB0aGUgcHJvdmlkZXIgc2lnbi1pbiBwYWdlLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZ29vZ2xlX2NsaWVudF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IllvdXIgR29vZ2xlIE9BdXRoIGNsaWVudCBJRC4gVXNlZCB3aGVuIGNyZWF0aW5nIGEgR29vZ2xlIGNvbm5lY3Rvci4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6Imdvb2dsZV9jbGllbnRfc2VjcmV0IiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJZb3VyIEdvb2dsZSBPQXV0aCBjbGllbnQgc2VjcmV0LiBVc2VkIHdoZW4gY3JlYXRpbmcgYSBHb29nbGUgY29ubmVjdG9yLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY2FsZW5kYXJfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJDYWxlbmRhciBJRC4gQ2FuIGJlIHRoZSBncmFudCdzIGVtYWlsIGFkZHJlc3Mgb3IgJ3ByaW1hcnknIGZvciB0aGUgZGVmYXVsdCBjYWxlbmRhci4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImV2ZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRXZlbnQgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGNyZWF0aW5nIG9yIGxpc3RpbmcgZXZlbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibWVzc2FnZV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik1lc3NhZ2UgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGxpc3Rpbmcgb3Igc2VuZGluZyBtZXNzYWdlcy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InRocmVhZF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlRocmVhZCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gbGlzdGluZyB0aHJlYWRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZHJhZnRfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJEcmFmdCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgZHJhZnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZm9sZGVyX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRm9sZGVyIG9yIGxhYmVsIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBsaXN0aW5nIGZvbGRlcnMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhdHRhY2htZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiQXR0YWNobWVudCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gbGlzdGluZyBtZXNzYWdlIGF0dGFjaG1lbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY29udGFjdF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkNvbnRhY3QgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGxpc3Rpbmcgb3IgY3JlYXRpbmcgY29udGFjdHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJub3RldGFrZXJfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJOb3RldGFrZXIgSUQuIFNldCBhZnRlciBpbnZpdGluZyBhIG5vdGV0YWtlciBib3QgdG8gYSBtZWV0aW5nLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoidGVtcGxhdGVfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJNZXNzYWdlIHRlbXBsYXRlIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyB0ZW1wbGF0ZXMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3b3JrZmxvd19pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IldvcmtmbG93IElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyB3b3JrZmxvd3MuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJzY2hlZHVsZV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNjaGVkdWxlIElEIGZvciBFeHRyYWN0QUkgb3BlcmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImRvbWFpbl9uYW1lIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRG9tYWluIG5hbWUgZm9yIGN1c3RvbSBkb21haW4gb3BlcmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNvbmZpZ3VyYXRpb25faWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJTY2hlZHVsZXIgY29uZmlndXJhdGlvbiBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgYSBjb25maWd1cmF0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5Ijoic2Vzc2lvbl9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNjaGVkdWxlciBzZXNzaW9uIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyBhIHNlc3Npb24uIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJib29raW5nX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiQm9va2luZyBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgYSBib29raW5nLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZ3JvdXBfZXZlbnRfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJHcm91cCBldmVudCBJRCBmb3IgY29sbGFib3JhdGl2ZSBzY2hlZHVsaW5nIHdpdGggbXVsdGlwbGUgcGFydGljaXBhbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5Ijoic2NoZWR1bGVyU2Vzc2lvblRva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJTaG9ydC1saXZlZCBzZXNzaW9uIHRva2VuIGZvciBwdWJsaWMtZmFjaW5nIFNjaGVkdWxlciBlbmRwb2ludHMgKEF2YWlsYWJpbGl0eSwgQm9va2luZ3MpLiBDcmVhdGVkIHZpYSB0aGUgU2Vzc2lvbnMgZW5kcG9pbnQuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ2Ml9zY2hlZHVsZXJfc2x1ZyIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNsdWcgZnJvbSBhIHYyIFNjaGVkdWxlciBwYWdlLiBVc2VkIGZvciBtaWdyYXRpbmcgdjIgc2NoZWR1bGluZyBwYWdlcyB0byB2MyBjb25maWd1cmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InBhZ2VfdG9rZW4iLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJQYWdpbmF0aW9uIGN1cnNvci4gUGFzcyB0aGUgbmV4dF9jdXJzb3IgdmFsdWUgZnJvbSBhIGxpc3QgcmVzcG9uc2UgdG8gZ2V0IHRoZSBuZXh0IHBhZ2Ugb2YgcmVzdWx0cy4iLCJlbmFibGVkIjp0cnVlfV0=)  ## Enable compression to optimize performance  The Email, Calendar, Contacts, and Scheduler APIs return gzip-compressed responses when your request includes the [`Accept-Encoding: gzip`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Accept-Encoding) header. Most HTTP libraries negotiate and decompress gzip responses automatically. With curl, use `--compressed`. Nylas skips compression for responses under about 200 bytes.  Compression pairs well with [query parameters](#query-parameters) that limit the number of objects returned and [field selection](#reduce-response-size-with-field-selection) that limits which fields come back in each object. For the full walkthrough, including webhook, Pub/Sub, and SNS compression, see [Reducing payload size with compression](/docs/dev-guide/best-practices/compression/).  ## Query parameters  Nylas allows you to include query parameters in `GET` requests that return a list of results. Query parameters let you narrow the results Nylas returns, meaning fewer requests to the provider and less data for your application to sift through. For more information, see [Rate limits in Nylas](/docs/dev-guide/platform/rate-limits/).  The table below shows the query parameters you can use for the `GET` requests in the Email, Calendar, Contacts, and Notetaker APIs.  | Endpoint                                                                                          | Query parameters                                                                                                                                                                                                                                                                               | | :------------------------------------------------------------------------------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | | [`GET /v3/grants/<NYLAS_GRANT_ID>/calendars`](/docs/reference/api/calendar/get-all-calendars/)    | `limit`, `page_token`, `metadata_pair`, `select`                                                                                                                                                                                                                                               | | [`GET /v3/grants/<NYLAS_GRANT_ID>/events`](/docs/reference/api/events/get-all-events/)            | `calendar_id` (required), `limit`, `page_token`, `show_cancelled`, `title`, `description`, `ical_uid`, `location`, `start`, `end`, `master_event_id`, `metadata_pair`, `busy`, `updated_before`, `updated_after`, `attendees`, `event_type`, `expand_recurring`, `tentative_as_busy`, `select` | | [`GET /v3/grants/<NYLAS_GRANT_ID>/drafts`](/docs/reference/api/drafts/get-drafts/)                | `limit`, `page_token`, `subject`, `any_email`, `to`, `cc`, `bcc`, `starred`, `thread_id`, `has_attachment`, `query_imap`, `select`                                                                                                                                                             | | [`GET /v3/grants/<NYLAS_GRANT_ID>/messages`](/docs/reference/api/messages/get-messages/)          | `limit`, `page_token`, `subject`, `any_email`, `to`, `from`, `cc`, `bcc`, `in`, `unread`, `starred`, `thread_id`, `received_before`, `received_after`, `has_attachment`, `fields`, `search_query_native`, `metadata_pair`, `query_imap`, `shared_from`, `select`                               | | [`GET /v3/grants/<NYLAS_GRANT_ID>/threads`](/docs/reference/api/threads/get-threads/)             | `limit`, `page_token`, `subject`, `any_email`, `to`, `from`, `cc`, `bcc`, `in`, `unread`, `starred`, `latest_message_before`, `latest_message_after`, `has_attachment`, `search_query_native`, `earliest_message_date`, `shared_folder_id`, `shared_from`, `select`                            | | [`GET /v3/grants/<NYLAS_GRANT_ID>/folders`](/docs/reference/api/folders/get-folder/)              | `limit`, `page_token`, `parent_id`, `include_hidden_folders`, `shared_from`, `single_level`, `select`                                                                                                                                                                                          | | [`GET /v3/grants/<NYLAS_GRANT_ID>/contacts`](/docs/reference/api/contacts/list-contact/)          | `limit`, `page_token`, `email`, `phone_number`, `source`, `group`, `recurse`, `metadata_pair`, `select`                                                                                                                                                                                        | | [`GET /v3/grants/<NYLAS_GRANT_ID>/notetakers`](/docs/reference/api/notetaker/get-all-notetakers/) | `limit`, `page_token`, `prev_page_token`, `join_time_start`, `join_time_end`, `state`, `order_by`, `order_direction`                                                                                                                                                                           |  You can use the `limit` parameter to set the maximum number of results Nylas returns for your request. Nylas recommends setting a lower `limit` if you encounter rate limits on the provider. For more information, see [Avoiding rate limits in Nylas](/docs/dev-guide/best-practices/rate-limits/).  Nylas supports case-insensitive partial matches for some query parameters:  - `description`, `location`, and `title` in [Get all Events requests](/docs/reference/api/events/get-all-events/). - `subject` in [Get all Messages](/docs/reference/api/messages/get-messages/), [Get all Drafts](/docs/reference/api/drafts/get-drafts/), and [Get all Threads](/docs/reference/api/threads/get-threads/) requests.  If the specified field contains the query term, Nylas matches it regardless of the case. For example, if you set the `subject` query parameter to `march` in a Get all Messages request, Nylas might return the following messages:  - \"Company **March** Meeting\" - \"Today in history: Mussolini's **march** on Rome\" - \"Your coupon code: **mARch**\"  Since Nylas matches keywords, it won't return the following messages:  - \"Confirmation code: abc**March**123\" - \"**M**cDonald's golden **arch**es\"  ## Pagination  Nylas might return multiple pages of data when you make a \"Get all\" request (for example, [Get all Events](/docs/reference/api/events/get-all-events/)). When this happens, Nylas includes the `next_cursor` field in its response. You can pass the value of `next_cursor` as the `page_token` query parameter in your next request to get the next page of results.  You can use the `limit` parameter to specify the maximum number of results you want in one page of data. If you see rate limits from the provider, try using a smaller `limit` value.  | Query Parameter | Type    | Description                                                                                                                       | | :-------------- | :------ | :-------------------------------------------------------------------------------------------------------------------------------- | | `limit`         | integer | The number of objects to return, up to a maximum of `200` (defaults to `50`).                                                     | | `page_token`    | string  | An identifier that specifies which page of data to return. This value should be taken from the `next_cursor` response body field. |  ## Updating objects  `PUT` and `PATCH` requests behave similarly in Nylas: when you make a request, Nylas replaces all data in the nested object with the information you define. Because of this, your request might fail if you don't include all mandatory fields.  Nylas doesn't erase the data from fields that you don't include in your request, so you can define only the mandatory fields and any that you want to update.  ## Grant ID patterns  Nylas supports multiple patterns for identifying grants in API calls. This flexibility allows you to reference grants using the identifier that's most convenient for your application, whether that's the Nylas grant ID, the user's email address, an external ID from your system, or a special shorthand syntax.  All endpoint paths that include `{grant_id}` support these patterns. For example, you can use any of these patterns with endpoints like `/v3/grants/{grant_id}/messages`, `/v3/grants/{grant_id}/events`, `/v3/grants/{grant_id}/contacts`, and others.  | Pattern                  | Description                                                                                                                                                                                                             | Authorization           | | :----------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------- | | `<grant_id>`             | The Nylas grant ID (for example, `GET /v3/grants/e19f8e1a-eb1c-4673-b602-ba4a189b18bd/messages`). This is the standard format.                                                                                          | API key or access token | | `grant:<grant_id>`       | Explicitly prefixed Nylas grant ID (for example, `GET /v3/grants/grant:e19f8e1a-eb1c-4673-b602-ba4a189b18bd/messages`). This format is useful for clarity when working with multiple identifier types.                  | API key or access token | | `<email_address>`        | The email address associated with the grant (for example, `GET /v3/grants/user@example.com/messages`). Nylas looks up the grant associated with this email address.                                                     | API key or access token | | `email:<email_address>`  | Explicitly prefixed email address (for example, `GET /v3/grants/email:user@example.com/messages`). This format is useful for clarity when the email address might be ambiguous.                                         | API key or access token | | `external:<external_id>` | An external ID from your system (for example, `GET /v3/grants/external:user-12345/messages`). This allows you to reference grants using your own identifiers. For more information, see the External IDs documentation. | API key or access token | | `me`                     | A special shorthand syntax (for example, `GET /v3/grants/me/messages`). Nylas looks up the grant associated with the request's access token.                                                                            | Access token only       |  The `me` syntax is particularly useful for client-side applications where you authenticate end users with access tokens. You can't use this syntax with API key authorization, because there is no grant associated with an API key.  ## Metadata  You can use the `metadata` object to add key-value pairs to Calendar, Event, Message, Draft, and Contact objects so you can store custom data with them. Contact Groups don't support metadata. Keys and values must be strings, and metadata can't be nested. If you want to filter on metadata, you must write values to one of the five [Nylas-specific keys](#metadata-keys-and-filtering).  For more information, see the [Metadata documentation](/docs/dev-guide/metadata/).  ### Metadata keys and filtering  Nylas reserves five metadata keys (`key1`, `key2`, `key3`, `key4`, `key5`) and indexes their contents. In availability requests, Nylas uses `key5` to identify events that count towards the round-robin calculation. Scheduler sets `key5` to the Configuration ID on the events it books. For more information, see [Group availability and booking best practices](/docs/v3/calendar/group-booking/#round-robin-max-fairness-groups).  You can add values to each of these reserved keys, and filter by them with the `metadata_pair` query parameter, as in the following examples:  - `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/calendars?metadata_pair=key1:on-site` - `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/events?calendar_id=<CALENDAR_ID>&metadata_pair=key1:on-site` - `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/contacts?metadata_pair=key1:customer-123`  You can't combine `metadata_pair` with provider filters. For example, `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/calendars?metadata_pair=key1:plan-party&title=Birthday` returns an error. Event and Calendar queries accept `calendar_id`, `start`, `end`, and pagination parameters alongside `metadata_pair`. When you filter Messages or Drafts with `metadata_pair`, you can combine it only with `limit`, `page_token`, `select`, and `fields`. All other query parameters, including date filters like `received_before` and `received_after`, count as provider filters, and Nylas returns an error.  Results filtered by `metadata_pair` aren't returned in date order. Nylas pages through them oldest-tagged first, in the order metadata was first added to each object, so recently tagged objects appear on the last pages. To find them, follow `next_cursor` until the last page. The order of objects within a single page isn't guaranteed.  For Contacts, you can't combine `metadata_pair` with `email`, `phone_number`, `group`, `recurse`, or a non-default `source`. Pagination with `limit` and `page_token` is supported. Metadata is owned by Nylas and is never written to the provider's contact or vCard. Omitting `metadata` from an update preserves it, sending an object replaces it, and sending `{}` clears it.  ## Reduce response size with field selection  Field selection allows you to use the `select` query parameter to specify which fields you want Nylas to include in the response.  You can use field selection for all Nylas API endpoints, _except_ the following:  - All `DELETE` endpoints. - All Attachments endpoints. - All Smart Compose endpoints. - The Send Message endpoint. - The Create a Draft endpoint.  Field selection helps to reduce the size of the response, improves latency, and helps you avoid rate limiting issues. You can also use it in cases where you want to avoid working with information from your users that you think might be sensitive.  Field selection can evaluate top-level object fields only. You cannot use it to return only nested fields.  <div id=\"admonition-info\">📝 <b>Note</b>: Nylas strongly suggests you always use field selection, so you only get the data that you need.</div>  For example, the following request specifies Nylas should return only the `id` and `name` fields of the Calendar object.  ```bash curl --request GET \\   --url 'https://api.us.nylas.com/v3/grants/me/calendars?select=id,name' ```  The response payload includes only the `id` and `name` fields in the `data` object, as in the example below.  ```json {   \"request_id\": \"5fa64c92-e840-4357-86b9-2aa364d35b88\",   \"data\": [     {       \"id\": \"5d3qmne77v32r8l4phyuksl2x\",       \"name\": \"My Calendar\"     },     {       \"id\": \"5d3qmne77v32r23aphyuksl2x\",       \"name\": \"My Calendar 2\"     }   ] } ```  ## Nylas encoding  Response bodies are always UTF-8 encoded JSON objects, unless explicitly documented otherwise. 

    The version of the OpenAPI document: v3
    Generated by OpenAPI Generator (https://openapi-generator.tech)

    Do not edit the class manually.
"""  # noqa: E501


import warnings
from pydantic import validate_call, Field, StrictFloat, StrictStr, StrictInt
from typing import Any, Dict, List, Optional, Tuple, Union
from typing_extensions import Annotated

from pydantic import Field, StrictBool, StrictInt, StrictStr, field_validator
from typing import Optional
from typing_extensions import Annotated
from nylas_python_sdk.models.delete_bookings_id200_response import DeleteBookingsId200Response
from nylas_python_sdk.models.event_batch_request import EventBatchRequest
from nylas_python_sdk.models.event_create import EventCreate
from nylas_python_sdk.models.event_send_rsvp import EventSendRsvp
from nylas_python_sdk.models.event_update import EventUpdate
from nylas_python_sdk.models.inline_object53 import InlineObject53
from nylas_python_sdk.models.inline_object54 import InlineObject54
from nylas_python_sdk.models.inline_object55 import InlineObject55
from nylas_python_sdk.models.inline_object56 import InlineObject56

from nylas_python_sdk.api_client import ApiClient, RequestSerialized
from nylas_python_sdk.api_response import ApiResponse
from nylas_python_sdk.rest import RESTResponseType
from nylas_python_sdk.sync_helper import run_sync


class EventsApi:
    """NOTE: This class is auto generated by OpenAPI Generator
    Ref: https://openapi-generator.tech

    Do not edit the class manually.
    """

    def __init__(self, api_client=None) -> None:
        if api_client is None:
            api_client = ApiClient.get_default()
        self.api_client = api_client


    @validate_call
    async def batch_events(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The ID of the calendar that every operation in the request applies to. You can use `primary` for the user's primary calendar.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_batch_request: EventBatchRequest,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about each change. Set to `false` to make the changes without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`, and Nylas runs none of the operations.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject55:
        """Create, update, and delete events in a batch

        Creates, updates, and deletes up to 50 events in one request. Only Google and Microsoft grants are supported.  Each operation in `operations` uses the same body as the [Create an event](/docs/reference/api/events/create-event/) or [Update an event](/docs/reference/api/events/put-events-id/) request, and returns the same event or error that the single-event request returns. The query parameters apply to every operation.  The response is `200` when every operation succeeds and `207` when one or more fail. Nylas doesn't roll back the operations that succeeded. `data[i]` is always the result of `operations[i]`.  ### Request rules  Nylas returns a `400` error and runs none of the operations when a request breaks one of these rules:  - `operations` has 1 to 50 items. - A `create` operation has a `body`. An `update` operation has an `event_id` and a `body`. A   `delete` operation has an `event_id`. - An `event_id` appears in only one operation. - An `event_id` doesn't contain `/`, `?`, `#`, `%`, `\\`, whitespace, or control characters,   and isn't made up only of dots. - (Google only) A recurring series and one of its occurrences aren't in the same request.   Several occurrences of the same series are allowed. - (Microsoft only) `notify_participants` isn't `false`.  ### Retry failed operations  Retry only the operations that failed, and check each result before you retry it:  - `provider_event_created: true` means the provider created the event before a later step   failed. Don't retry the operation, because a retry creates a duplicate event. - A `429` or `503` result with a message that starts with `Not attempted` means Nylas didn't   send the operation to the provider. It's safe to retry. Wait `retry_after` seconds first   when the result includes it. - Any other `429` result means the provider rate-limited the operation and didn't run it.   Retry it with exponential backoff. Google often doesn't return `retry_after`.  When the provider rate-limits an operation, Nylas doesn't send the operations that haven't started. Nylas also doesn't start an operation when fewer than 10 seconds of the 90-second request timeout remain.  ### Response time  A batch of 50 operations can take up to about a minute, and updates take longest. Set your HTTP client's timeout above 90 seconds. If the connection drops before you get a response, some operations might already have run, so check the calendar before you send the batch again.  ### Provider rate limits  Each operation counts against the provider's rate limits in the same way as a single-event request. A batch reduces the number of requests you make to Nylas. It doesn't reduce the provider quota you use.

        :param calendar_id: The ID of the calendar that every operation in the request applies to. You can use `primary` for the user's primary calendar. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_batch_request: (required)
        :type event_batch_request: EventBatchRequest
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param notify_participants: When `true`, the provider emails participants about each change. Set to `false` to make the changes without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`, and Nylas runs none of the operations.
        :type notify_participants: bool
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._batch_events_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_batch_request=event_batch_request,
            select=select,
            notify_participants=notify_participants,
            tentative_as_busy=tentative_as_busy,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject55",
            '207': "InlineObject55",
            '400': "Error1",
            '401': "Error9",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def batch_events_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The ID of the calendar that every operation in the request applies to. You can use `primary` for the user's primary calendar.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_batch_request: EventBatchRequest,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about each change. Set to `false` to make the changes without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`, and Nylas runs none of the operations.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject55]:
        """Create, update, and delete events in a batch

        Creates, updates, and deletes up to 50 events in one request. Only Google and Microsoft grants are supported.  Each operation in `operations` uses the same body as the [Create an event](/docs/reference/api/events/create-event/) or [Update an event](/docs/reference/api/events/put-events-id/) request, and returns the same event or error that the single-event request returns. The query parameters apply to every operation.  The response is `200` when every operation succeeds and `207` when one or more fail. Nylas doesn't roll back the operations that succeeded. `data[i]` is always the result of `operations[i]`.  ### Request rules  Nylas returns a `400` error and runs none of the operations when a request breaks one of these rules:  - `operations` has 1 to 50 items. - A `create` operation has a `body`. An `update` operation has an `event_id` and a `body`. A   `delete` operation has an `event_id`. - An `event_id` appears in only one operation. - An `event_id` doesn't contain `/`, `?`, `#`, `%`, `\\`, whitespace, or control characters,   and isn't made up only of dots. - (Google only) A recurring series and one of its occurrences aren't in the same request.   Several occurrences of the same series are allowed. - (Microsoft only) `notify_participants` isn't `false`.  ### Retry failed operations  Retry only the operations that failed, and check each result before you retry it:  - `provider_event_created: true` means the provider created the event before a later step   failed. Don't retry the operation, because a retry creates a duplicate event. - A `429` or `503` result with a message that starts with `Not attempted` means Nylas didn't   send the operation to the provider. It's safe to retry. Wait `retry_after` seconds first   when the result includes it. - Any other `429` result means the provider rate-limited the operation and didn't run it.   Retry it with exponential backoff. Google often doesn't return `retry_after`.  When the provider rate-limits an operation, Nylas doesn't send the operations that haven't started. Nylas also doesn't start an operation when fewer than 10 seconds of the 90-second request timeout remain.  ### Response time  A batch of 50 operations can take up to about a minute, and updates take longest. Set your HTTP client's timeout above 90 seconds. If the connection drops before you get a response, some operations might already have run, so check the calendar before you send the batch again.  ### Provider rate limits  Each operation counts against the provider's rate limits in the same way as a single-event request. A batch reduces the number of requests you make to Nylas. It doesn't reduce the provider quota you use.

        :param calendar_id: The ID of the calendar that every operation in the request applies to. You can use `primary` for the user's primary calendar. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_batch_request: (required)
        :type event_batch_request: EventBatchRequest
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param notify_participants: When `true`, the provider emails participants about each change. Set to `false` to make the changes without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`, and Nylas runs none of the operations.
        :type notify_participants: bool
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._batch_events_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_batch_request=event_batch_request,
            select=select,
            notify_participants=notify_participants,
            tentative_as_busy=tentative_as_busy,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject55",
            '207': "InlineObject55",
            '400': "Error1",
            '401': "Error9",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def batch_events_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The ID of the calendar that every operation in the request applies to. You can use `primary` for the user's primary calendar.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_batch_request: EventBatchRequest,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about each change. Set to `false` to make the changes without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`, and Nylas runs none of the operations.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Create, update, and delete events in a batch

        Creates, updates, and deletes up to 50 events in one request. Only Google and Microsoft grants are supported.  Each operation in `operations` uses the same body as the [Create an event](/docs/reference/api/events/create-event/) or [Update an event](/docs/reference/api/events/put-events-id/) request, and returns the same event or error that the single-event request returns. The query parameters apply to every operation.  The response is `200` when every operation succeeds and `207` when one or more fail. Nylas doesn't roll back the operations that succeeded. `data[i]` is always the result of `operations[i]`.  ### Request rules  Nylas returns a `400` error and runs none of the operations when a request breaks one of these rules:  - `operations` has 1 to 50 items. - A `create` operation has a `body`. An `update` operation has an `event_id` and a `body`. A   `delete` operation has an `event_id`. - An `event_id` appears in only one operation. - An `event_id` doesn't contain `/`, `?`, `#`, `%`, `\\`, whitespace, or control characters,   and isn't made up only of dots. - (Google only) A recurring series and one of its occurrences aren't in the same request.   Several occurrences of the same series are allowed. - (Microsoft only) `notify_participants` isn't `false`.  ### Retry failed operations  Retry only the operations that failed, and check each result before you retry it:  - `provider_event_created: true` means the provider created the event before a later step   failed. Don't retry the operation, because a retry creates a duplicate event. - A `429` or `503` result with a message that starts with `Not attempted` means Nylas didn't   send the operation to the provider. It's safe to retry. Wait `retry_after` seconds first   when the result includes it. - Any other `429` result means the provider rate-limited the operation and didn't run it.   Retry it with exponential backoff. Google often doesn't return `retry_after`.  When the provider rate-limits an operation, Nylas doesn't send the operations that haven't started. Nylas also doesn't start an operation when fewer than 10 seconds of the 90-second request timeout remain.  ### Response time  A batch of 50 operations can take up to about a minute, and updates take longest. Set your HTTP client's timeout above 90 seconds. If the connection drops before you get a response, some operations might already have run, so check the calendar before you send the batch again.  ### Provider rate limits  Each operation counts against the provider's rate limits in the same way as a single-event request. A batch reduces the number of requests you make to Nylas. It doesn't reduce the provider quota you use.

        :param calendar_id: The ID of the calendar that every operation in the request applies to. You can use `primary` for the user's primary calendar. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_batch_request: (required)
        :type event_batch_request: EventBatchRequest
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param notify_participants: When `true`, the provider emails participants about each change. Set to `false` to make the changes without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`, and Nylas runs none of the operations.
        :type notify_participants: bool
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._batch_events_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_batch_request=event_batch_request,
            select=select,
            notify_participants=notify_participants,
            tentative_as_busy=tentative_as_busy,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject55",
            '207': "InlineObject55",
            '400': "Error1",
            '401': "Error9",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def batch_events_sync(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The ID of the calendar that every operation in the request applies to. You can use `primary` for the user's primary calendar.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_batch_request: EventBatchRequest,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about each change. Set to `false` to make the changes without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`, and Nylas runs none of the operations.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject55:
        """Create, update, and delete events in a batch (synchronous)

        Synchronous variant of :meth:`batch_events`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.batch_events(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_batch_request=event_batch_request,
                select=select,
                notify_participants=notify_participants,
                tentative_as_busy=tentative_as_busy,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def batch_events_sync_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The ID of the calendar that every operation in the request applies to. You can use `primary` for the user's primary calendar.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_batch_request: EventBatchRequest,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about each change. Set to `false` to make the changes without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`, and Nylas runs none of the operations.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject55]:
        """Create, update, and delete events in a batch (synchronous)

        Synchronous variant of :meth:`batch_events_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.batch_events_with_http_info(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_batch_request=event_batch_request,
                select=select,
                notify_participants=notify_participants,
                tentative_as_busy=tentative_as_busy,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def batch_events_sync_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The ID of the calendar that every operation in the request applies to. You can use `primary` for the user's primary calendar.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_batch_request: EventBatchRequest,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about each change. Set to `false` to make the changes without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`, and Nylas runs none of the operations.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Create, update, and delete events in a batch (synchronous)

        Synchronous variant of :meth:`batch_events_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.batch_events_without_preload_content(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_batch_request=event_batch_request,
                select=select,
                notify_participants=notify_participants,
                tentative_as_busy=tentative_as_busy,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _batch_events_serialize(
        self,
        calendar_id,
        grant_id,
        event_batch_request,
        select,
        notify_participants,
        tentative_as_busy,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        # process the query parameters
        if calendar_id is not None:
            
            _query_params.append(('calendar_id', calendar_id))
            
        if select is not None:
            
            _query_params.append(('select', select))
            
        if notify_participants is not None:
            
            _query_params.append(('notify_participants', notify_participants))
            
        if tentative_as_busy is not None:
            
            _query_params.append(('tentative_as_busy', tentative_as_busy))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter
        if event_batch_request is not None:
            _body_params = event_batch_request


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )

        # set the HTTP header `Content-Type`
        if _content_type:
            self.api_client._set_header(_header_params, 'Content-Type', _content_type)
        else:
            _default_content_type = (
                self.api_client.select_header_content_type(
                    [
                        'application/json'
                    ]
                )
            )
            if _default_content_type is not None:
                self.api_client._set_header(_header_params, 'Content-Type', _default_content_type)

        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='POST',
            resource_path='/v3/grants/{grant_id}/events/batch',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def create_event(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_create: Optional[EventCreate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject54:
        """Create an event

        Creates an event.  Agent Account grants return `201 Created`. All other grants return `200 OK`.  Agent Account grants ignore the `select` query parameter and return the full Event object.  ### Microsoft limitations  Microsoft always sends email notifications about changes to events. If you set `notify_participants=false` on a Microsoft grant, Nylas returns a `400` error.  ### iCloud limitations  - iCloud ignores the `notify_participants` field and always sends email notifications about changes to events. - Email addresses that are registered with iCloud will not receive `notify_participants` notifications containing the event. These events are automatically added to the iCloud calendar. - Participants' information might be replaced by their iCloud alias. For example, if the organizer's email address is `example@icloud.com` and their iCloud account was registered with `example@gmail.com`, you might encounter cases where `example@icloud.com` is replaced with `example@gmail.com`.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param notify_participants: When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.
        :type notify_participants: bool
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param event_create:
        :type event_create: EventCreate
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._create_event_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            select=select,
            notify_participants=notify_participants,
            tentative_as_busy=tentative_as_busy,
            event_create=event_create,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject54",
            '201': "InlineObject54",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def create_event_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_create: Optional[EventCreate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject54]:
        """Create an event

        Creates an event.  Agent Account grants return `201 Created`. All other grants return `200 OK`.  Agent Account grants ignore the `select` query parameter and return the full Event object.  ### Microsoft limitations  Microsoft always sends email notifications about changes to events. If you set `notify_participants=false` on a Microsoft grant, Nylas returns a `400` error.  ### iCloud limitations  - iCloud ignores the `notify_participants` field and always sends email notifications about changes to events. - Email addresses that are registered with iCloud will not receive `notify_participants` notifications containing the event. These events are automatically added to the iCloud calendar. - Participants' information might be replaced by their iCloud alias. For example, if the organizer's email address is `example@icloud.com` and their iCloud account was registered with `example@gmail.com`, you might encounter cases where `example@icloud.com` is replaced with `example@gmail.com`.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param notify_participants: When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.
        :type notify_participants: bool
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param event_create:
        :type event_create: EventCreate
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._create_event_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            select=select,
            notify_participants=notify_participants,
            tentative_as_busy=tentative_as_busy,
            event_create=event_create,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject54",
            '201': "InlineObject54",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def create_event_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_create: Optional[EventCreate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Create an event

        Creates an event.  Agent Account grants return `201 Created`. All other grants return `200 OK`.  Agent Account grants ignore the `select` query parameter and return the full Event object.  ### Microsoft limitations  Microsoft always sends email notifications about changes to events. If you set `notify_participants=false` on a Microsoft grant, Nylas returns a `400` error.  ### iCloud limitations  - iCloud ignores the `notify_participants` field and always sends email notifications about changes to events. - Email addresses that are registered with iCloud will not receive `notify_participants` notifications containing the event. These events are automatically added to the iCloud calendar. - Participants' information might be replaced by their iCloud alias. For example, if the organizer's email address is `example@icloud.com` and their iCloud account was registered with `example@gmail.com`, you might encounter cases where `example@icloud.com` is replaced with `example@gmail.com`.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param notify_participants: When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.
        :type notify_participants: bool
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param event_create:
        :type event_create: EventCreate
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._create_event_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            select=select,
            notify_participants=notify_participants,
            tentative_as_busy=tentative_as_busy,
            event_create=event_create,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject54",
            '201': "InlineObject54",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def create_event_sync(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_create: Optional[EventCreate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject54:
        """Create an event (synchronous)

        Synchronous variant of :meth:`create_event`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.create_event(
                calendar_id=calendar_id,
                grant_id=grant_id,
                select=select,
                notify_participants=notify_participants,
                tentative_as_busy=tentative_as_busy,
                event_create=event_create,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def create_event_sync_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_create: Optional[EventCreate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject54]:
        """Create an event (synchronous)

        Synchronous variant of :meth:`create_event_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.create_event_with_http_info(
                calendar_id=calendar_id,
                grant_id=grant_id,
                select=select,
                notify_participants=notify_participants,
                tentative_as_busy=tentative_as_busy,
                event_create=event_create,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def create_event_sync_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_create: Optional[EventCreate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Create an event (synchronous)

        Synchronous variant of :meth:`create_event_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.create_event_without_preload_content(
                calendar_id=calendar_id,
                grant_id=grant_id,
                select=select,
                notify_participants=notify_participants,
                tentative_as_busy=tentative_as_busy,
                event_create=event_create,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _create_event_serialize(
        self,
        calendar_id,
        grant_id,
        select,
        notify_participants,
        tentative_as_busy,
        event_create,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        # process the query parameters
        if calendar_id is not None:
            
            _query_params.append(('calendar_id', calendar_id))
            
        if select is not None:
            
            _query_params.append(('select', select))
            
        if notify_participants is not None:
            
            _query_params.append(('notify_participants', notify_participants))
            
        if tentative_as_busy is not None:
            
            _query_params.append(('tentative_as_busy', tentative_as_busy))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter
        if event_create is not None:
            _body_params = event_create


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )

        # set the HTTP header `Content-Type`
        if _content_type:
            self.api_client._set_header(_header_params, 'Content-Type', _content_type)
        else:
            _default_content_type = (
                self.api_client.select_header_content_type(
                    [
                        'application/json'
                    ]
                )
            )
            if _default_content_type is not None:
                self.api_client._set_header(_header_params, 'Content-Type', _default_content_type)

        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='POST',
            resource_path='/v3/grants/{grant_id}/events',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def delete_events_id(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> DeleteBookingsId200Response:
        """Delete an event

        Delete the specified event.  Google sends deleted events to the \"Trash\" folder, and you can read them for a period of time using the `show_cancelled` query parameter.  Microsoft deletes events immediately.

        :param calendar_id: The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param notify_participants: When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.
        :type notify_participants: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._delete_events_id_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            notify_participants=notify_participants,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DeleteBookingsId200Response",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def delete_events_id_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[DeleteBookingsId200Response]:
        """Delete an event

        Delete the specified event.  Google sends deleted events to the \"Trash\" folder, and you can read them for a period of time using the `show_cancelled` query parameter.  Microsoft deletes events immediately.

        :param calendar_id: The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param notify_participants: When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.
        :type notify_participants: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._delete_events_id_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            notify_participants=notify_participants,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DeleteBookingsId200Response",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def delete_events_id_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Delete an event

        Delete the specified event.  Google sends deleted events to the \"Trash\" folder, and you can read them for a period of time using the `show_cancelled` query parameter.  Microsoft deletes events immediately.

        :param calendar_id: The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param notify_participants: When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.
        :type notify_participants: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._delete_events_id_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            notify_participants=notify_participants,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DeleteBookingsId200Response",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def delete_events_id_sync(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> DeleteBookingsId200Response:
        """Delete an event (synchronous)

        Synchronous variant of :meth:`delete_events_id`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_events_id(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                notify_participants=notify_participants,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def delete_events_id_sync_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[DeleteBookingsId200Response]:
        """Delete an event (synchronous)

        Synchronous variant of :meth:`delete_events_id_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_events_id_with_http_info(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                notify_participants=notify_participants,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def delete_events_id_sync_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Delete an event (synchronous)

        Synchronous variant of :meth:`delete_events_id_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_events_id_without_preload_content(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                notify_participants=notify_participants,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _delete_events_id_serialize(
        self,
        calendar_id,
        grant_id,
        event_id,
        notify_participants,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        if event_id is not None:
            _path_params['event_id'] = event_id
        # process the query parameters
        if calendar_id is not None:
            
            _query_params.append(('calendar_id', calendar_id))
            
        if notify_participants is not None:
            
            _query_params.append(('notify_participants', notify_participants))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='DELETE',
            resource_path='/v3/grants/{grant_id}/events/{event_id}',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def get_all_events(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        attendees: Annotated[Optional[StrictStr], Field(description="(Not supported for Agent Accounts or virtual calendars) Filter for events that include the specified attendees. This parameter accepts a comma-delimited list of email addresses.")] = None,
        busy: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud) Filter for events with the specified `busy` status.")] = None,
        description: Annotated[Optional[StrictStr], Field(description="Filter for events matching the specified description. The filter is case insensitive and will match partial descriptions.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        event_type: Annotated[Optional[StrictStr], Field(description="(Google only) Filter for events with the specified event type. You can pass this query parameter multiple times to select or exclude multiple event types. For example, `event_type=default&event_type=outOfOffice` returns all events that are default or `OOO`, and excludes any events that are `focusTime` or that have a `workingLocation`.  If you don't specify an event type, Nylas uses `default` to filter for regular events that don't have another specific type.")] = None,
        expand_recurring: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns all recurring events within the specified time range, including individual occurrences of the recurring event. Otherwise, Nylas only returns the parent event and any event overrides (individual occurrences that have been edited) in the time range.  Use `false` when your application needs series parents with their recurrence rules and edited occurrences instead of every occurrence. This parameter remains supported and defaults to `true`. To import and synchronize a time window, see [Import Events](/docs/reference/api/events/import-events/). By default, Google Import returns expanded occurrences without series parents or recurrence rules. Set `recurrence_mode=series` on Import Events if you need its series representation instead.")] = None,
        ical_uid: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for events with the specified `ical_uid`. You _cannot_ apply other filters if you use this parameter.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        location: Annotated[Optional[StrictStr], Field(description="Filter for events with the specified location. The filter is case insensitive and will match partial locations.")] = None,
        master_event_id: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for instances of recurring events with the specified `master_event_id`.  `master_event_id` is _not_ respected by metadata filtering.  When using `master_event_id` to fetch recurring events with a Google grant, the order of the results will not be sorted chronologically. Instead, Nylas returns the unchanged occurrences first, followed by the modified occurrences. For example, if you have a recurring event with the following occurrences: - 2025-01-01 - 2025-01-02 - 2025-01-03  But you modify the time of the second occurrence to 2025-01-02, the results will be: - 2025-01-01 - 2025-01-03 - 2025-01-02 (modified)")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        show_cancelled: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud or EWS) If `true`, Nylas includes events whose `status` is `cancelled`.  Different providers have different semantics for cancelled events:  - **Google**: An event is considered cancelled after a user deletes it from their calendar, until it's eventually hard-deleted and is no longer readable. - **Microsoft**: An event is considered cancelled if the user is invited to an event and the organizer deletes it. The cancelled version of the event stays on the participants' calendars until they delete it manually.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        title: Annotated[Optional[StrictStr], Field(description="Filter for events that match the specified title. The filter is case insensitive and will match partial titles.")] = None,
        updated_after: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated after the specified time, in seconds using the Unix timestamp format.  `updated_after` is _not_ respected by metadata filtering.")] = None,
        updated_before: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated before the specified time, in seconds using the Unix timestamp format.  `updated_before` is _not_ respected by metadata filtering.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject53:
        """Return all events

        Returns all events on the user's calendars.  Agent Account grants ignore the `select` query parameter and return full Event objects.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param attendees: (Not supported for Agent Accounts or virtual calendars) Filter for events that include the specified attendees. This parameter accepts a comma-delimited list of email addresses.
        :type attendees: str
        :param busy: (Not supported for iCloud) Filter for events with the specified `busy` status.
        :type busy: bool
        :param description: Filter for events matching the specified description. The filter is case insensitive and will match partial descriptions.
        :type description: str
        :param end: Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type end: int
        :param event_type: (Google only) Filter for events with the specified event type. You can pass this query parameter multiple times to select or exclude multiple event types. For example, `event_type=default&event_type=outOfOffice` returns all events that are default or `OOO`, and excludes any events that are `focusTime` or that have a `workingLocation`.  If you don't specify an event type, Nylas uses `default` to filter for regular events that don't have another specific type.
        :type event_type: str
        :param expand_recurring: When `true`, Nylas returns all recurring events within the specified time range, including individual occurrences of the recurring event. Otherwise, Nylas only returns the parent event and any event overrides (individual occurrences that have been edited) in the time range.  Use `false` when your application needs series parents with their recurrence rules and edited occurrences instead of every occurrence. This parameter remains supported and defaults to `true`. To import and synchronize a time window, see [Import Events](/docs/reference/api/events/import-events/). By default, Google Import returns expanded occurrences without series parents or recurrence rules. Set `recurrence_mode=series` on Import Events if you need its series representation instead.
        :type expand_recurring: bool
        :param ical_uid: (Not supported for iCloud) Filter for events with the specified `ical_uid`. You _cannot_ apply other filters if you use this parameter.
        :type ical_uid: str
        :param limit: The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param location: Filter for events with the specified location. The filter is case insensitive and will match partial locations.
        :type location: str
        :param master_event_id: (Not supported for iCloud) Filter for instances of recurring events with the specified `master_event_id`.  `master_event_id` is _not_ respected by metadata filtering.  When using `master_event_id` to fetch recurring events with a Google grant, the order of the results will not be sorted chronologically. Instead, Nylas returns the unchanged occurrences first, followed by the modified occurrences. For example, if you have a recurring event with the following occurrences: - 2025-01-01 - 2025-01-02 - 2025-01-03  But you modify the time of the second occurrence to 2025-01-02, the results will be: - 2025-01-01 - 2025-01-03 - 2025-01-02 (modified)
        :type master_event_id: str
        :param metadata_pair: Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.
        :type metadata_pair: str
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param show_cancelled: (Not supported for iCloud or EWS) If `true`, Nylas includes events whose `status` is `cancelled`.  Different providers have different semantics for cancelled events:  - **Google**: An event is considered cancelled after a user deletes it from their calendar, until it's eventually hard-deleted and is no longer readable. - **Microsoft**: An event is considered cancelled if the user is invited to an event and the organizer deletes it. The cancelled version of the event stays on the participants' calendars until they delete it manually.
        :type show_cancelled: bool
        :param start: Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type start: int
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param title: Filter for events that match the specified title. The filter is case insensitive and will match partial titles.
        :type title: str
        :param updated_after: (Google, Microsoft, and EWS only) Filter for events that have been updated after the specified time, in seconds using the Unix timestamp format.  `updated_after` is _not_ respected by metadata filtering.
        :type updated_after: int
        :param updated_before: (Google, Microsoft, and EWS only) Filter for events that have been updated before the specified time, in seconds using the Unix timestamp format.  `updated_before` is _not_ respected by metadata filtering.
        :type updated_before: int
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_all_events_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            attendees=attendees,
            busy=busy,
            description=description,
            end=end,
            event_type=event_type,
            expand_recurring=expand_recurring,
            ical_uid=ical_uid,
            limit=limit,
            location=location,
            master_event_id=master_event_id,
            metadata_pair=metadata_pair,
            page_token=page_token,
            select=select,
            show_cancelled=show_cancelled,
            start=start,
            tentative_as_busy=tentative_as_busy,
            title=title,
            updated_after=updated_after,
            updated_before=updated_before,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject53",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def get_all_events_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        attendees: Annotated[Optional[StrictStr], Field(description="(Not supported for Agent Accounts or virtual calendars) Filter for events that include the specified attendees. This parameter accepts a comma-delimited list of email addresses.")] = None,
        busy: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud) Filter for events with the specified `busy` status.")] = None,
        description: Annotated[Optional[StrictStr], Field(description="Filter for events matching the specified description. The filter is case insensitive and will match partial descriptions.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        event_type: Annotated[Optional[StrictStr], Field(description="(Google only) Filter for events with the specified event type. You can pass this query parameter multiple times to select or exclude multiple event types. For example, `event_type=default&event_type=outOfOffice` returns all events that are default or `OOO`, and excludes any events that are `focusTime` or that have a `workingLocation`.  If you don't specify an event type, Nylas uses `default` to filter for regular events that don't have another specific type.")] = None,
        expand_recurring: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns all recurring events within the specified time range, including individual occurrences of the recurring event. Otherwise, Nylas only returns the parent event and any event overrides (individual occurrences that have been edited) in the time range.  Use `false` when your application needs series parents with their recurrence rules and edited occurrences instead of every occurrence. This parameter remains supported and defaults to `true`. To import and synchronize a time window, see [Import Events](/docs/reference/api/events/import-events/). By default, Google Import returns expanded occurrences without series parents or recurrence rules. Set `recurrence_mode=series` on Import Events if you need its series representation instead.")] = None,
        ical_uid: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for events with the specified `ical_uid`. You _cannot_ apply other filters if you use this parameter.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        location: Annotated[Optional[StrictStr], Field(description="Filter for events with the specified location. The filter is case insensitive and will match partial locations.")] = None,
        master_event_id: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for instances of recurring events with the specified `master_event_id`.  `master_event_id` is _not_ respected by metadata filtering.  When using `master_event_id` to fetch recurring events with a Google grant, the order of the results will not be sorted chronologically. Instead, Nylas returns the unchanged occurrences first, followed by the modified occurrences. For example, if you have a recurring event with the following occurrences: - 2025-01-01 - 2025-01-02 - 2025-01-03  But you modify the time of the second occurrence to 2025-01-02, the results will be: - 2025-01-01 - 2025-01-03 - 2025-01-02 (modified)")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        show_cancelled: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud or EWS) If `true`, Nylas includes events whose `status` is `cancelled`.  Different providers have different semantics for cancelled events:  - **Google**: An event is considered cancelled after a user deletes it from their calendar, until it's eventually hard-deleted and is no longer readable. - **Microsoft**: An event is considered cancelled if the user is invited to an event and the organizer deletes it. The cancelled version of the event stays on the participants' calendars until they delete it manually.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        title: Annotated[Optional[StrictStr], Field(description="Filter for events that match the specified title. The filter is case insensitive and will match partial titles.")] = None,
        updated_after: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated after the specified time, in seconds using the Unix timestamp format.  `updated_after` is _not_ respected by metadata filtering.")] = None,
        updated_before: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated before the specified time, in seconds using the Unix timestamp format.  `updated_before` is _not_ respected by metadata filtering.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject53]:
        """Return all events

        Returns all events on the user's calendars.  Agent Account grants ignore the `select` query parameter and return full Event objects.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param attendees: (Not supported for Agent Accounts or virtual calendars) Filter for events that include the specified attendees. This parameter accepts a comma-delimited list of email addresses.
        :type attendees: str
        :param busy: (Not supported for iCloud) Filter for events with the specified `busy` status.
        :type busy: bool
        :param description: Filter for events matching the specified description. The filter is case insensitive and will match partial descriptions.
        :type description: str
        :param end: Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type end: int
        :param event_type: (Google only) Filter for events with the specified event type. You can pass this query parameter multiple times to select or exclude multiple event types. For example, `event_type=default&event_type=outOfOffice` returns all events that are default or `OOO`, and excludes any events that are `focusTime` or that have a `workingLocation`.  If you don't specify an event type, Nylas uses `default` to filter for regular events that don't have another specific type.
        :type event_type: str
        :param expand_recurring: When `true`, Nylas returns all recurring events within the specified time range, including individual occurrences of the recurring event. Otherwise, Nylas only returns the parent event and any event overrides (individual occurrences that have been edited) in the time range.  Use `false` when your application needs series parents with their recurrence rules and edited occurrences instead of every occurrence. This parameter remains supported and defaults to `true`. To import and synchronize a time window, see [Import Events](/docs/reference/api/events/import-events/). By default, Google Import returns expanded occurrences without series parents or recurrence rules. Set `recurrence_mode=series` on Import Events if you need its series representation instead.
        :type expand_recurring: bool
        :param ical_uid: (Not supported for iCloud) Filter for events with the specified `ical_uid`. You _cannot_ apply other filters if you use this parameter.
        :type ical_uid: str
        :param limit: The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param location: Filter for events with the specified location. The filter is case insensitive and will match partial locations.
        :type location: str
        :param master_event_id: (Not supported for iCloud) Filter for instances of recurring events with the specified `master_event_id`.  `master_event_id` is _not_ respected by metadata filtering.  When using `master_event_id` to fetch recurring events with a Google grant, the order of the results will not be sorted chronologically. Instead, Nylas returns the unchanged occurrences first, followed by the modified occurrences. For example, if you have a recurring event with the following occurrences: - 2025-01-01 - 2025-01-02 - 2025-01-03  But you modify the time of the second occurrence to 2025-01-02, the results will be: - 2025-01-01 - 2025-01-03 - 2025-01-02 (modified)
        :type master_event_id: str
        :param metadata_pair: Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.
        :type metadata_pair: str
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param show_cancelled: (Not supported for iCloud or EWS) If `true`, Nylas includes events whose `status` is `cancelled`.  Different providers have different semantics for cancelled events:  - **Google**: An event is considered cancelled after a user deletes it from their calendar, until it's eventually hard-deleted and is no longer readable. - **Microsoft**: An event is considered cancelled if the user is invited to an event and the organizer deletes it. The cancelled version of the event stays on the participants' calendars until they delete it manually.
        :type show_cancelled: bool
        :param start: Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type start: int
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param title: Filter for events that match the specified title. The filter is case insensitive and will match partial titles.
        :type title: str
        :param updated_after: (Google, Microsoft, and EWS only) Filter for events that have been updated after the specified time, in seconds using the Unix timestamp format.  `updated_after` is _not_ respected by metadata filtering.
        :type updated_after: int
        :param updated_before: (Google, Microsoft, and EWS only) Filter for events that have been updated before the specified time, in seconds using the Unix timestamp format.  `updated_before` is _not_ respected by metadata filtering.
        :type updated_before: int
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_all_events_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            attendees=attendees,
            busy=busy,
            description=description,
            end=end,
            event_type=event_type,
            expand_recurring=expand_recurring,
            ical_uid=ical_uid,
            limit=limit,
            location=location,
            master_event_id=master_event_id,
            metadata_pair=metadata_pair,
            page_token=page_token,
            select=select,
            show_cancelled=show_cancelled,
            start=start,
            tentative_as_busy=tentative_as_busy,
            title=title,
            updated_after=updated_after,
            updated_before=updated_before,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject53",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def get_all_events_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        attendees: Annotated[Optional[StrictStr], Field(description="(Not supported for Agent Accounts or virtual calendars) Filter for events that include the specified attendees. This parameter accepts a comma-delimited list of email addresses.")] = None,
        busy: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud) Filter for events with the specified `busy` status.")] = None,
        description: Annotated[Optional[StrictStr], Field(description="Filter for events matching the specified description. The filter is case insensitive and will match partial descriptions.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        event_type: Annotated[Optional[StrictStr], Field(description="(Google only) Filter for events with the specified event type. You can pass this query parameter multiple times to select or exclude multiple event types. For example, `event_type=default&event_type=outOfOffice` returns all events that are default or `OOO`, and excludes any events that are `focusTime` or that have a `workingLocation`.  If you don't specify an event type, Nylas uses `default` to filter for regular events that don't have another specific type.")] = None,
        expand_recurring: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns all recurring events within the specified time range, including individual occurrences of the recurring event. Otherwise, Nylas only returns the parent event and any event overrides (individual occurrences that have been edited) in the time range.  Use `false` when your application needs series parents with their recurrence rules and edited occurrences instead of every occurrence. This parameter remains supported and defaults to `true`. To import and synchronize a time window, see [Import Events](/docs/reference/api/events/import-events/). By default, Google Import returns expanded occurrences without series parents or recurrence rules. Set `recurrence_mode=series` on Import Events if you need its series representation instead.")] = None,
        ical_uid: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for events with the specified `ical_uid`. You _cannot_ apply other filters if you use this parameter.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        location: Annotated[Optional[StrictStr], Field(description="Filter for events with the specified location. The filter is case insensitive and will match partial locations.")] = None,
        master_event_id: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for instances of recurring events with the specified `master_event_id`.  `master_event_id` is _not_ respected by metadata filtering.  When using `master_event_id` to fetch recurring events with a Google grant, the order of the results will not be sorted chronologically. Instead, Nylas returns the unchanged occurrences first, followed by the modified occurrences. For example, if you have a recurring event with the following occurrences: - 2025-01-01 - 2025-01-02 - 2025-01-03  But you modify the time of the second occurrence to 2025-01-02, the results will be: - 2025-01-01 - 2025-01-03 - 2025-01-02 (modified)")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        show_cancelled: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud or EWS) If `true`, Nylas includes events whose `status` is `cancelled`.  Different providers have different semantics for cancelled events:  - **Google**: An event is considered cancelled after a user deletes it from their calendar, until it's eventually hard-deleted and is no longer readable. - **Microsoft**: An event is considered cancelled if the user is invited to an event and the organizer deletes it. The cancelled version of the event stays on the participants' calendars until they delete it manually.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        title: Annotated[Optional[StrictStr], Field(description="Filter for events that match the specified title. The filter is case insensitive and will match partial titles.")] = None,
        updated_after: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated after the specified time, in seconds using the Unix timestamp format.  `updated_after` is _not_ respected by metadata filtering.")] = None,
        updated_before: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated before the specified time, in seconds using the Unix timestamp format.  `updated_before` is _not_ respected by metadata filtering.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return all events

        Returns all events on the user's calendars.  Agent Account grants ignore the `select` query parameter and return full Event objects.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param attendees: (Not supported for Agent Accounts or virtual calendars) Filter for events that include the specified attendees. This parameter accepts a comma-delimited list of email addresses.
        :type attendees: str
        :param busy: (Not supported for iCloud) Filter for events with the specified `busy` status.
        :type busy: bool
        :param description: Filter for events matching the specified description. The filter is case insensitive and will match partial descriptions.
        :type description: str
        :param end: Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type end: int
        :param event_type: (Google only) Filter for events with the specified event type. You can pass this query parameter multiple times to select or exclude multiple event types. For example, `event_type=default&event_type=outOfOffice` returns all events that are default or `OOO`, and excludes any events that are `focusTime` or that have a `workingLocation`.  If you don't specify an event type, Nylas uses `default` to filter for regular events that don't have another specific type.
        :type event_type: str
        :param expand_recurring: When `true`, Nylas returns all recurring events within the specified time range, including individual occurrences of the recurring event. Otherwise, Nylas only returns the parent event and any event overrides (individual occurrences that have been edited) in the time range.  Use `false` when your application needs series parents with their recurrence rules and edited occurrences instead of every occurrence. This parameter remains supported and defaults to `true`. To import and synchronize a time window, see [Import Events](/docs/reference/api/events/import-events/). By default, Google Import returns expanded occurrences without series parents or recurrence rules. Set `recurrence_mode=series` on Import Events if you need its series representation instead.
        :type expand_recurring: bool
        :param ical_uid: (Not supported for iCloud) Filter for events with the specified `ical_uid`. You _cannot_ apply other filters if you use this parameter.
        :type ical_uid: str
        :param limit: The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param location: Filter for events with the specified location. The filter is case insensitive and will match partial locations.
        :type location: str
        :param master_event_id: (Not supported for iCloud) Filter for instances of recurring events with the specified `master_event_id`.  `master_event_id` is _not_ respected by metadata filtering.  When using `master_event_id` to fetch recurring events with a Google grant, the order of the results will not be sorted chronologically. Instead, Nylas returns the unchanged occurrences first, followed by the modified occurrences. For example, if you have a recurring event with the following occurrences: - 2025-01-01 - 2025-01-02 - 2025-01-03  But you modify the time of the second occurrence to 2025-01-02, the results will be: - 2025-01-01 - 2025-01-03 - 2025-01-02 (modified)
        :type master_event_id: str
        :param metadata_pair: Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.
        :type metadata_pair: str
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param show_cancelled: (Not supported for iCloud or EWS) If `true`, Nylas includes events whose `status` is `cancelled`.  Different providers have different semantics for cancelled events:  - **Google**: An event is considered cancelled after a user deletes it from their calendar, until it's eventually hard-deleted and is no longer readable. - **Microsoft**: An event is considered cancelled if the user is invited to an event and the organizer deletes it. The cancelled version of the event stays on the participants' calendars until they delete it manually.
        :type show_cancelled: bool
        :param start: Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type start: int
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param title: Filter for events that match the specified title. The filter is case insensitive and will match partial titles.
        :type title: str
        :param updated_after: (Google, Microsoft, and EWS only) Filter for events that have been updated after the specified time, in seconds using the Unix timestamp format.  `updated_after` is _not_ respected by metadata filtering.
        :type updated_after: int
        :param updated_before: (Google, Microsoft, and EWS only) Filter for events that have been updated before the specified time, in seconds using the Unix timestamp format.  `updated_before` is _not_ respected by metadata filtering.
        :type updated_before: int
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_all_events_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            attendees=attendees,
            busy=busy,
            description=description,
            end=end,
            event_type=event_type,
            expand_recurring=expand_recurring,
            ical_uid=ical_uid,
            limit=limit,
            location=location,
            master_event_id=master_event_id,
            metadata_pair=metadata_pair,
            page_token=page_token,
            select=select,
            show_cancelled=show_cancelled,
            start=start,
            tentative_as_busy=tentative_as_busy,
            title=title,
            updated_after=updated_after,
            updated_before=updated_before,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject53",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_all_events_sync(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        attendees: Annotated[Optional[StrictStr], Field(description="(Not supported for Agent Accounts or virtual calendars) Filter for events that include the specified attendees. This parameter accepts a comma-delimited list of email addresses.")] = None,
        busy: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud) Filter for events with the specified `busy` status.")] = None,
        description: Annotated[Optional[StrictStr], Field(description="Filter for events matching the specified description. The filter is case insensitive and will match partial descriptions.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        event_type: Annotated[Optional[StrictStr], Field(description="(Google only) Filter for events with the specified event type. You can pass this query parameter multiple times to select or exclude multiple event types. For example, `event_type=default&event_type=outOfOffice` returns all events that are default or `OOO`, and excludes any events that are `focusTime` or that have a `workingLocation`.  If you don't specify an event type, Nylas uses `default` to filter for regular events that don't have another specific type.")] = None,
        expand_recurring: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns all recurring events within the specified time range, including individual occurrences of the recurring event. Otherwise, Nylas only returns the parent event and any event overrides (individual occurrences that have been edited) in the time range.  Use `false` when your application needs series parents with their recurrence rules and edited occurrences instead of every occurrence. This parameter remains supported and defaults to `true`. To import and synchronize a time window, see [Import Events](/docs/reference/api/events/import-events/). By default, Google Import returns expanded occurrences without series parents or recurrence rules. Set `recurrence_mode=series` on Import Events if you need its series representation instead.")] = None,
        ical_uid: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for events with the specified `ical_uid`. You _cannot_ apply other filters if you use this parameter.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        location: Annotated[Optional[StrictStr], Field(description="Filter for events with the specified location. The filter is case insensitive and will match partial locations.")] = None,
        master_event_id: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for instances of recurring events with the specified `master_event_id`.  `master_event_id` is _not_ respected by metadata filtering.  When using `master_event_id` to fetch recurring events with a Google grant, the order of the results will not be sorted chronologically. Instead, Nylas returns the unchanged occurrences first, followed by the modified occurrences. For example, if you have a recurring event with the following occurrences: - 2025-01-01 - 2025-01-02 - 2025-01-03  But you modify the time of the second occurrence to 2025-01-02, the results will be: - 2025-01-01 - 2025-01-03 - 2025-01-02 (modified)")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        show_cancelled: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud or EWS) If `true`, Nylas includes events whose `status` is `cancelled`.  Different providers have different semantics for cancelled events:  - **Google**: An event is considered cancelled after a user deletes it from their calendar, until it's eventually hard-deleted and is no longer readable. - **Microsoft**: An event is considered cancelled if the user is invited to an event and the organizer deletes it. The cancelled version of the event stays on the participants' calendars until they delete it manually.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        title: Annotated[Optional[StrictStr], Field(description="Filter for events that match the specified title. The filter is case insensitive and will match partial titles.")] = None,
        updated_after: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated after the specified time, in seconds using the Unix timestamp format.  `updated_after` is _not_ respected by metadata filtering.")] = None,
        updated_before: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated before the specified time, in seconds using the Unix timestamp format.  `updated_before` is _not_ respected by metadata filtering.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject53:
        """Return all events (synchronous)

        Synchronous variant of :meth:`get_all_events`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_all_events(
                calendar_id=calendar_id,
                grant_id=grant_id,
                attendees=attendees,
                busy=busy,
                description=description,
                end=end,
                event_type=event_type,
                expand_recurring=expand_recurring,
                ical_uid=ical_uid,
                limit=limit,
                location=location,
                master_event_id=master_event_id,
                metadata_pair=metadata_pair,
                page_token=page_token,
                select=select,
                show_cancelled=show_cancelled,
                start=start,
                tentative_as_busy=tentative_as_busy,
                title=title,
                updated_after=updated_after,
                updated_before=updated_before,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_all_events_sync_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        attendees: Annotated[Optional[StrictStr], Field(description="(Not supported for Agent Accounts or virtual calendars) Filter for events that include the specified attendees. This parameter accepts a comma-delimited list of email addresses.")] = None,
        busy: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud) Filter for events with the specified `busy` status.")] = None,
        description: Annotated[Optional[StrictStr], Field(description="Filter for events matching the specified description. The filter is case insensitive and will match partial descriptions.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        event_type: Annotated[Optional[StrictStr], Field(description="(Google only) Filter for events with the specified event type. You can pass this query parameter multiple times to select or exclude multiple event types. For example, `event_type=default&event_type=outOfOffice` returns all events that are default or `OOO`, and excludes any events that are `focusTime` or that have a `workingLocation`.  If you don't specify an event type, Nylas uses `default` to filter for regular events that don't have another specific type.")] = None,
        expand_recurring: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns all recurring events within the specified time range, including individual occurrences of the recurring event. Otherwise, Nylas only returns the parent event and any event overrides (individual occurrences that have been edited) in the time range.  Use `false` when your application needs series parents with their recurrence rules and edited occurrences instead of every occurrence. This parameter remains supported and defaults to `true`. To import and synchronize a time window, see [Import Events](/docs/reference/api/events/import-events/). By default, Google Import returns expanded occurrences without series parents or recurrence rules. Set `recurrence_mode=series` on Import Events if you need its series representation instead.")] = None,
        ical_uid: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for events with the specified `ical_uid`. You _cannot_ apply other filters if you use this parameter.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        location: Annotated[Optional[StrictStr], Field(description="Filter for events with the specified location. The filter is case insensitive and will match partial locations.")] = None,
        master_event_id: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for instances of recurring events with the specified `master_event_id`.  `master_event_id` is _not_ respected by metadata filtering.  When using `master_event_id` to fetch recurring events with a Google grant, the order of the results will not be sorted chronologically. Instead, Nylas returns the unchanged occurrences first, followed by the modified occurrences. For example, if you have a recurring event with the following occurrences: - 2025-01-01 - 2025-01-02 - 2025-01-03  But you modify the time of the second occurrence to 2025-01-02, the results will be: - 2025-01-01 - 2025-01-03 - 2025-01-02 (modified)")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        show_cancelled: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud or EWS) If `true`, Nylas includes events whose `status` is `cancelled`.  Different providers have different semantics for cancelled events:  - **Google**: An event is considered cancelled after a user deletes it from their calendar, until it's eventually hard-deleted and is no longer readable. - **Microsoft**: An event is considered cancelled if the user is invited to an event and the organizer deletes it. The cancelled version of the event stays on the participants' calendars until they delete it manually.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        title: Annotated[Optional[StrictStr], Field(description="Filter for events that match the specified title. The filter is case insensitive and will match partial titles.")] = None,
        updated_after: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated after the specified time, in seconds using the Unix timestamp format.  `updated_after` is _not_ respected by metadata filtering.")] = None,
        updated_before: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated before the specified time, in seconds using the Unix timestamp format.  `updated_before` is _not_ respected by metadata filtering.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject53]:
        """Return all events (synchronous)

        Synchronous variant of :meth:`get_all_events_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_all_events_with_http_info(
                calendar_id=calendar_id,
                grant_id=grant_id,
                attendees=attendees,
                busy=busy,
                description=description,
                end=end,
                event_type=event_type,
                expand_recurring=expand_recurring,
                ical_uid=ical_uid,
                limit=limit,
                location=location,
                master_event_id=master_event_id,
                metadata_pair=metadata_pair,
                page_token=page_token,
                select=select,
                show_cancelled=show_cancelled,
                start=start,
                tentative_as_busy=tentative_as_busy,
                title=title,
                updated_after=updated_after,
                updated_before=updated_before,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_all_events_sync_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        attendees: Annotated[Optional[StrictStr], Field(description="(Not supported for Agent Accounts or virtual calendars) Filter for events that include the specified attendees. This parameter accepts a comma-delimited list of email addresses.")] = None,
        busy: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud) Filter for events with the specified `busy` status.")] = None,
        description: Annotated[Optional[StrictStr], Field(description="Filter for events matching the specified description. The filter is case insensitive and will match partial descriptions.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        event_type: Annotated[Optional[StrictStr], Field(description="(Google only) Filter for events with the specified event type. You can pass this query parameter multiple times to select or exclude multiple event types. For example, `event_type=default&event_type=outOfOffice` returns all events that are default or `OOO`, and excludes any events that are `focusTime` or that have a `workingLocation`.  If you don't specify an event type, Nylas uses `default` to filter for regular events that don't have another specific type.")] = None,
        expand_recurring: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns all recurring events within the specified time range, including individual occurrences of the recurring event. Otherwise, Nylas only returns the parent event and any event overrides (individual occurrences that have been edited) in the time range.  Use `false` when your application needs series parents with their recurrence rules and edited occurrences instead of every occurrence. This parameter remains supported and defaults to `true`. To import and synchronize a time window, see [Import Events](/docs/reference/api/events/import-events/). By default, Google Import returns expanded occurrences without series parents or recurrence rules. Set `recurrence_mode=series` on Import Events if you need its series representation instead.")] = None,
        ical_uid: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for events with the specified `ical_uid`. You _cannot_ apply other filters if you use this parameter.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        location: Annotated[Optional[StrictStr], Field(description="Filter for events with the specified location. The filter is case insensitive and will match partial locations.")] = None,
        master_event_id: Annotated[Optional[StrictStr], Field(description="(Not supported for iCloud) Filter for instances of recurring events with the specified `master_event_id`.  `master_event_id` is _not_ respected by metadata filtering.  When using `master_event_id` to fetch recurring events with a Google grant, the order of the results will not be sorted chronologically. Instead, Nylas returns the unchanged occurrences first, followed by the modified occurrences. For example, if you have a recurring event with the following occurrences: - 2025-01-01 - 2025-01-02 - 2025-01-03  But you modify the time of the second occurrence to 2025-01-02, the results will be: - 2025-01-01 - 2025-01-03 - 2025-01-02 (modified)")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        show_cancelled: Annotated[Optional[StrictBool], Field(description="(Not supported for iCloud or EWS) If `true`, Nylas includes events whose `status` is `cancelled`.  Different providers have different semantics for cancelled events:  - **Google**: An event is considered cancelled after a user deletes it from their calendar, until it's eventually hard-deleted and is no longer readable. - **Microsoft**: An event is considered cancelled if the user is invited to an event and the organizer deletes it. The cancelled version of the event stays on the participants' calendars until they delete it manually.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        title: Annotated[Optional[StrictStr], Field(description="Filter for events that match the specified title. The filter is case insensitive and will match partial titles.")] = None,
        updated_after: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated after the specified time, in seconds using the Unix timestamp format.  `updated_after` is _not_ respected by metadata filtering.")] = None,
        updated_before: Annotated[Optional[StrictInt], Field(description="(Google, Microsoft, and EWS only) Filter for events that have been updated before the specified time, in seconds using the Unix timestamp format.  `updated_before` is _not_ respected by metadata filtering.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return all events (synchronous)

        Synchronous variant of :meth:`get_all_events_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_all_events_without_preload_content(
                calendar_id=calendar_id,
                grant_id=grant_id,
                attendees=attendees,
                busy=busy,
                description=description,
                end=end,
                event_type=event_type,
                expand_recurring=expand_recurring,
                ical_uid=ical_uid,
                limit=limit,
                location=location,
                master_event_id=master_event_id,
                metadata_pair=metadata_pair,
                page_token=page_token,
                select=select,
                show_cancelled=show_cancelled,
                start=start,
                tentative_as_busy=tentative_as_busy,
                title=title,
                updated_after=updated_after,
                updated_before=updated_before,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_all_events_serialize(
        self,
        calendar_id,
        grant_id,
        attendees,
        busy,
        description,
        end,
        event_type,
        expand_recurring,
        ical_uid,
        limit,
        location,
        master_event_id,
        metadata_pair,
        page_token,
        select,
        show_cancelled,
        start,
        tentative_as_busy,
        title,
        updated_after,
        updated_before,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        # process the query parameters
        if attendees is not None:
            
            _query_params.append(('attendees', attendees))
            
        if busy is not None:
            
            _query_params.append(('busy', busy))
            
        if calendar_id is not None:
            
            _query_params.append(('calendar_id', calendar_id))
            
        if description is not None:
            
            _query_params.append(('description', description))
            
        if end is not None:
            
            _query_params.append(('end', end))
            
        if event_type is not None:
            
            _query_params.append(('event_type', event_type))
            
        if expand_recurring is not None:
            
            _query_params.append(('expand_recurring', expand_recurring))
            
        if ical_uid is not None:
            
            _query_params.append(('ical_uid', ical_uid))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        if location is not None:
            
            _query_params.append(('location', location))
            
        if master_event_id is not None:
            
            _query_params.append(('master_event_id', master_event_id))
            
        if metadata_pair is not None:
            
            _query_params.append(('metadata_pair', metadata_pair))
            
        if page_token is not None:
            
            _query_params.append(('page_token', page_token))
            
        if select is not None:
            
            _query_params.append(('select', select))
            
        if show_cancelled is not None:
            
            _query_params.append(('show_cancelled', show_cancelled))
            
        if start is not None:
            
            _query_params.append(('start', start))
            
        if tentative_as_busy is not None:
            
            _query_params.append(('tentative_as_busy', tentative_as_busy))
            
        if title is not None:
            
            _query_params.append(('title', title))
            
        if updated_after is not None:
            
            _query_params.append(('updated_after', updated_after))
            
        if updated_before is not None:
            
            _query_params.append(('updated_before', updated_before))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/grants/{grant_id}/events',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def get_events_id(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject54:
        """Return an event

        Returns the specified event.  Agent Account grants ignore the `select` query parameter and return the full Event object.

        :param calendar_id: The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_events_id_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            select=select,
            tentative_as_busy=tentative_as_busy,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject54",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def get_events_id_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject54]:
        """Return an event

        Returns the specified event.  Agent Account grants ignore the `select` query parameter and return the full Event object.

        :param calendar_id: The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_events_id_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            select=select,
            tentative_as_busy=tentative_as_busy,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject54",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def get_events_id_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return an event

        Returns the specified event.  Agent Account grants ignore the `select` query parameter and return the full Event object.

        :param calendar_id: The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_events_id_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            select=select,
            tentative_as_busy=tentative_as_busy,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject54",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_events_id_sync(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject54:
        """Return an event (synchronous)

        Synchronous variant of :meth:`get_events_id`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_events_id(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                select=select,
                tentative_as_busy=tentative_as_busy,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_events_id_sync_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject54]:
        """Return an event (synchronous)

        Synchronous variant of :meth:`get_events_id_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_events_id_with_http_info(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                select=select,
                tentative_as_busy=tentative_as_busy,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_events_id_sync_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return an event (synchronous)

        Synchronous variant of :meth:`get_events_id_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_events_id_without_preload_content(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                select=select,
                tentative_as_busy=tentative_as_busy,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_events_id_serialize(
        self,
        calendar_id,
        grant_id,
        event_id,
        select,
        tentative_as_busy,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        if event_id is not None:
            _path_params['event_id'] = event_id
        # process the query parameters
        if calendar_id is not None:
            
            _query_params.append(('calendar_id', calendar_id))
            
        if select is not None:
            
            _query_params.append(('select', select))
            
        if tentative_as_busy is not None:
            
            _query_params.append(('tentative_as_busy', tentative_as_busy))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/grants/{grant_id}/events/{event_id}',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def import_events(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        limit: Annotated[Optional[Annotated[int, Field(le=500, strict=True)]], Field(description="Specifies the maximum number of events Nylas returns in a single page of results. The actual number of events Nylas returns might be lower than this limit, even if other events match your query parameters.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        recurrence_mode: Annotated[Optional[StrictStr], Field(description="Supported for Google, Microsoft Graph, iCloud, and Exchange (EWS). Choose a consistent Import Events recurrence representation across providers:  - `expanded`: Returns active individual occurrences and single events in the requested window,   including edited occurrences, without series parents or recurrence rules. Cancelled records   are excluded. Reconcile deletions only after fetching every page of the same window snapshot. - `series`: Returns series parents with recurrence rules and relevant overrides instead of   ordinary occurrences. Parents can start outside the requested window. Collect all pages and   merge exclusions using `master_event_id` and `original_start_time` before expanding a series.   Google series mode requires calendar permissions to read event details, not just free/busy.  Omit this parameter to preserve existing behavior: Google returns expanded results with its existing cancellation handling; Microsoft Graph, iCloud, and EWS retain their existing non-expanded series listing behavior. Import does not change the default for List Events or deprecate `expand_recurring=false`.  These modes return window snapshots, not deletion change feeds. Keep the same mode, calendar, window, limit, and field selection while paginating. A page token cannot be reused with another mode or with the parameter omitted. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation handling and snapshot reconciliation.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject53:
        """Import events

        Returns a list of recurring events, recurring event exceptions, and single events from the specified calendar within a given time frame. This is useful when you want to import, store, and synchronize events from the time frame to your application (for example, to enrich events with custom data or integrate events into your own calendaring solution).  By default, recurring-event results differ by provider:  - **Google:** Returns individual occurrences in the requested window, including edited and   cancelled occurrences. Cancelled occurrences have `status=cancelled`. Series parents and   their recurrence rules (`RRULE`) are not returned. - **Microsoft:** Returns the series parent for ordinary occurrences and returns edits individually.   A window containing only an edit can return the edit alone. A returned parent can start   outside the window and includes the `RRULE` and `EXDATE` values for edits and deletions. - **iCloud and EWS:** Retain their existing non-expanded listing behavior with series parents   and provider-supplied overrides and exclusions.  Use [List Events](/docs/reference/api/events/get-all-events/) with `expand_recurring=false` when you need series parents, recurrence rules, and edited occurrences instead of every occurrence. The parameter remains supported and defaults to `true` on List Events. Import Events does not accept `expand_recurring`. With Google's default Import behavior, use List Events for non-expanded results or set `recurrence_mode=series` on Import Events. See [Choose List Events or Import Events](/docs/v3/calendar/recurring-events/#choose-list-events-or-import-events) for a comparison.  Set `recurrence_mode=expanded` or `recurrence_mode=series` to choose the same representation on Google, Microsoft Graph, iCloud, and EWS. Omitting the parameter preserves the provider-specific behavior above. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation and pagination requirements.  ### Limitations  - Nylas might return multiple instances of a single recurring event if the results are paginated. - The number of events Nylas returns might be lower than `limit`, even if others match your query parameters. - Events are not guaranteed to be sorted by their start time. - Nylas does not support [metadata](/docs/reference/api/#metadata) for this endpoint. - Nylas does not support this endpoint for virtual calendars. Requests on a virtual calendar grant return a `400` error. - The `end` value must be later than `start`. If the two values are equal, Nylas returns a `400` error. - Agent Account grants ignore the `select` query parameter and return full Event objects.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param limit: Specifies the maximum number of events Nylas returns in a single page of results. The actual number of events Nylas returns might be lower than this limit, even if other events match your query parameters.
        :type limit: int
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param start: Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type start: int
        :param end: Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type end: int
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param recurrence_mode: Supported for Google, Microsoft Graph, iCloud, and Exchange (EWS). Choose a consistent Import Events recurrence representation across providers:  - `expanded`: Returns active individual occurrences and single events in the requested window,   including edited occurrences, without series parents or recurrence rules. Cancelled records   are excluded. Reconcile deletions only after fetching every page of the same window snapshot. - `series`: Returns series parents with recurrence rules and relevant overrides instead of   ordinary occurrences. Parents can start outside the requested window. Collect all pages and   merge exclusions using `master_event_id` and `original_start_time` before expanding a series.   Google series mode requires calendar permissions to read event details, not just free/busy.  Omit this parameter to preserve existing behavior: Google returns expanded results with its existing cancellation handling; Microsoft Graph, iCloud, and EWS retain their existing non-expanded series listing behavior. Import does not change the default for List Events or deprecate `expand_recurring=false`.  These modes return window snapshots, not deletion change feeds. Keep the same mode, calendar, window, limit, and field selection while paginating. A page token cannot be reused with another mode or with the parameter omitted. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation handling and snapshot reconciliation.
        :type recurrence_mode: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._import_events_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            limit=limit,
            page_token=page_token,
            start=start,
            end=end,
            select=select,
            recurrence_mode=recurrence_mode,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject53",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def import_events_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        limit: Annotated[Optional[Annotated[int, Field(le=500, strict=True)]], Field(description="Specifies the maximum number of events Nylas returns in a single page of results. The actual number of events Nylas returns might be lower than this limit, even if other events match your query parameters.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        recurrence_mode: Annotated[Optional[StrictStr], Field(description="Supported for Google, Microsoft Graph, iCloud, and Exchange (EWS). Choose a consistent Import Events recurrence representation across providers:  - `expanded`: Returns active individual occurrences and single events in the requested window,   including edited occurrences, without series parents or recurrence rules. Cancelled records   are excluded. Reconcile deletions only after fetching every page of the same window snapshot. - `series`: Returns series parents with recurrence rules and relevant overrides instead of   ordinary occurrences. Parents can start outside the requested window. Collect all pages and   merge exclusions using `master_event_id` and `original_start_time` before expanding a series.   Google series mode requires calendar permissions to read event details, not just free/busy.  Omit this parameter to preserve existing behavior: Google returns expanded results with its existing cancellation handling; Microsoft Graph, iCloud, and EWS retain their existing non-expanded series listing behavior. Import does not change the default for List Events or deprecate `expand_recurring=false`.  These modes return window snapshots, not deletion change feeds. Keep the same mode, calendar, window, limit, and field selection while paginating. A page token cannot be reused with another mode or with the parameter omitted. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation handling and snapshot reconciliation.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject53]:
        """Import events

        Returns a list of recurring events, recurring event exceptions, and single events from the specified calendar within a given time frame. This is useful when you want to import, store, and synchronize events from the time frame to your application (for example, to enrich events with custom data or integrate events into your own calendaring solution).  By default, recurring-event results differ by provider:  - **Google:** Returns individual occurrences in the requested window, including edited and   cancelled occurrences. Cancelled occurrences have `status=cancelled`. Series parents and   their recurrence rules (`RRULE`) are not returned. - **Microsoft:** Returns the series parent for ordinary occurrences and returns edits individually.   A window containing only an edit can return the edit alone. A returned parent can start   outside the window and includes the `RRULE` and `EXDATE` values for edits and deletions. - **iCloud and EWS:** Retain their existing non-expanded listing behavior with series parents   and provider-supplied overrides and exclusions.  Use [List Events](/docs/reference/api/events/get-all-events/) with `expand_recurring=false` when you need series parents, recurrence rules, and edited occurrences instead of every occurrence. The parameter remains supported and defaults to `true` on List Events. Import Events does not accept `expand_recurring`. With Google's default Import behavior, use List Events for non-expanded results or set `recurrence_mode=series` on Import Events. See [Choose List Events or Import Events](/docs/v3/calendar/recurring-events/#choose-list-events-or-import-events) for a comparison.  Set `recurrence_mode=expanded` or `recurrence_mode=series` to choose the same representation on Google, Microsoft Graph, iCloud, and EWS. Omitting the parameter preserves the provider-specific behavior above. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation and pagination requirements.  ### Limitations  - Nylas might return multiple instances of a single recurring event if the results are paginated. - The number of events Nylas returns might be lower than `limit`, even if others match your query parameters. - Events are not guaranteed to be sorted by their start time. - Nylas does not support [metadata](/docs/reference/api/#metadata) for this endpoint. - Nylas does not support this endpoint for virtual calendars. Requests on a virtual calendar grant return a `400` error. - The `end` value must be later than `start`. If the two values are equal, Nylas returns a `400` error. - Agent Account grants ignore the `select` query parameter and return full Event objects.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param limit: Specifies the maximum number of events Nylas returns in a single page of results. The actual number of events Nylas returns might be lower than this limit, even if other events match your query parameters.
        :type limit: int
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param start: Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type start: int
        :param end: Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type end: int
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param recurrence_mode: Supported for Google, Microsoft Graph, iCloud, and Exchange (EWS). Choose a consistent Import Events recurrence representation across providers:  - `expanded`: Returns active individual occurrences and single events in the requested window,   including edited occurrences, without series parents or recurrence rules. Cancelled records   are excluded. Reconcile deletions only after fetching every page of the same window snapshot. - `series`: Returns series parents with recurrence rules and relevant overrides instead of   ordinary occurrences. Parents can start outside the requested window. Collect all pages and   merge exclusions using `master_event_id` and `original_start_time` before expanding a series.   Google series mode requires calendar permissions to read event details, not just free/busy.  Omit this parameter to preserve existing behavior: Google returns expanded results with its existing cancellation handling; Microsoft Graph, iCloud, and EWS retain their existing non-expanded series listing behavior. Import does not change the default for List Events or deprecate `expand_recurring=false`.  These modes return window snapshots, not deletion change feeds. Keep the same mode, calendar, window, limit, and field selection while paginating. A page token cannot be reused with another mode or with the parameter omitted. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation handling and snapshot reconciliation.
        :type recurrence_mode: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._import_events_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            limit=limit,
            page_token=page_token,
            start=start,
            end=end,
            select=select,
            recurrence_mode=recurrence_mode,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject53",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def import_events_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        limit: Annotated[Optional[Annotated[int, Field(le=500, strict=True)]], Field(description="Specifies the maximum number of events Nylas returns in a single page of results. The actual number of events Nylas returns might be lower than this limit, even if other events match your query parameters.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        recurrence_mode: Annotated[Optional[StrictStr], Field(description="Supported for Google, Microsoft Graph, iCloud, and Exchange (EWS). Choose a consistent Import Events recurrence representation across providers:  - `expanded`: Returns active individual occurrences and single events in the requested window,   including edited occurrences, without series parents or recurrence rules. Cancelled records   are excluded. Reconcile deletions only after fetching every page of the same window snapshot. - `series`: Returns series parents with recurrence rules and relevant overrides instead of   ordinary occurrences. Parents can start outside the requested window. Collect all pages and   merge exclusions using `master_event_id` and `original_start_time` before expanding a series.   Google series mode requires calendar permissions to read event details, not just free/busy.  Omit this parameter to preserve existing behavior: Google returns expanded results with its existing cancellation handling; Microsoft Graph, iCloud, and EWS retain their existing non-expanded series listing behavior. Import does not change the default for List Events or deprecate `expand_recurring=false`.  These modes return window snapshots, not deletion change feeds. Keep the same mode, calendar, window, limit, and field selection while paginating. A page token cannot be reused with another mode or with the parameter omitted. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation handling and snapshot reconciliation.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Import events

        Returns a list of recurring events, recurring event exceptions, and single events from the specified calendar within a given time frame. This is useful when you want to import, store, and synchronize events from the time frame to your application (for example, to enrich events with custom data or integrate events into your own calendaring solution).  By default, recurring-event results differ by provider:  - **Google:** Returns individual occurrences in the requested window, including edited and   cancelled occurrences. Cancelled occurrences have `status=cancelled`. Series parents and   their recurrence rules (`RRULE`) are not returned. - **Microsoft:** Returns the series parent for ordinary occurrences and returns edits individually.   A window containing only an edit can return the edit alone. A returned parent can start   outside the window and includes the `RRULE` and `EXDATE` values for edits and deletions. - **iCloud and EWS:** Retain their existing non-expanded listing behavior with series parents   and provider-supplied overrides and exclusions.  Use [List Events](/docs/reference/api/events/get-all-events/) with `expand_recurring=false` when you need series parents, recurrence rules, and edited occurrences instead of every occurrence. The parameter remains supported and defaults to `true` on List Events. Import Events does not accept `expand_recurring`. With Google's default Import behavior, use List Events for non-expanded results or set `recurrence_mode=series` on Import Events. See [Choose List Events or Import Events](/docs/v3/calendar/recurring-events/#choose-list-events-or-import-events) for a comparison.  Set `recurrence_mode=expanded` or `recurrence_mode=series` to choose the same representation on Google, Microsoft Graph, iCloud, and EWS. Omitting the parameter preserves the provider-specific behavior above. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation and pagination requirements.  ### Limitations  - Nylas might return multiple instances of a single recurring event if the results are paginated. - The number of events Nylas returns might be lower than `limit`, even if others match your query parameters. - Events are not guaranteed to be sorted by their start time. - Nylas does not support [metadata](/docs/reference/api/#metadata) for this endpoint. - Nylas does not support this endpoint for virtual calendars. Requests on a virtual calendar grant return a `400` error. - The `end` value must be later than `start`. If the two values are equal, Nylas returns a `400` error. - Agent Account grants ignore the `select` query parameter and return full Event objects.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param limit: Specifies the maximum number of events Nylas returns in a single page of results. The actual number of events Nylas returns might be lower than this limit, even if other events match your query parameters.
        :type limit: int
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param start: Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type start: int
        :param end: Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.
        :type end: int
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param recurrence_mode: Supported for Google, Microsoft Graph, iCloud, and Exchange (EWS). Choose a consistent Import Events recurrence representation across providers:  - `expanded`: Returns active individual occurrences and single events in the requested window,   including edited occurrences, without series parents or recurrence rules. Cancelled records   are excluded. Reconcile deletions only after fetching every page of the same window snapshot. - `series`: Returns series parents with recurrence rules and relevant overrides instead of   ordinary occurrences. Parents can start outside the requested window. Collect all pages and   merge exclusions using `master_event_id` and `original_start_time` before expanding a series.   Google series mode requires calendar permissions to read event details, not just free/busy.  Omit this parameter to preserve existing behavior: Google returns expanded results with its existing cancellation handling; Microsoft Graph, iCloud, and EWS retain their existing non-expanded series listing behavior. Import does not change the default for List Events or deprecate `expand_recurring=false`.  These modes return window snapshots, not deletion change feeds. Keep the same mode, calendar, window, limit, and field selection while paginating. A page token cannot be reused with another mode or with the parameter omitted. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation handling and snapshot reconciliation.
        :type recurrence_mode: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._import_events_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            limit=limit,
            page_token=page_token,
            start=start,
            end=end,
            select=select,
            recurrence_mode=recurrence_mode,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject53",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def import_events_sync(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        limit: Annotated[Optional[Annotated[int, Field(le=500, strict=True)]], Field(description="Specifies the maximum number of events Nylas returns in a single page of results. The actual number of events Nylas returns might be lower than this limit, even if other events match your query parameters.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        recurrence_mode: Annotated[Optional[StrictStr], Field(description="Supported for Google, Microsoft Graph, iCloud, and Exchange (EWS). Choose a consistent Import Events recurrence representation across providers:  - `expanded`: Returns active individual occurrences and single events in the requested window,   including edited occurrences, without series parents or recurrence rules. Cancelled records   are excluded. Reconcile deletions only after fetching every page of the same window snapshot. - `series`: Returns series parents with recurrence rules and relevant overrides instead of   ordinary occurrences. Parents can start outside the requested window. Collect all pages and   merge exclusions using `master_event_id` and `original_start_time` before expanding a series.   Google series mode requires calendar permissions to read event details, not just free/busy.  Omit this parameter to preserve existing behavior: Google returns expanded results with its existing cancellation handling; Microsoft Graph, iCloud, and EWS retain their existing non-expanded series listing behavior. Import does not change the default for List Events or deprecate `expand_recurring=false`.  These modes return window snapshots, not deletion change feeds. Keep the same mode, calendar, window, limit, and field selection while paginating. A page token cannot be reused with another mode or with the parameter omitted. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation handling and snapshot reconciliation.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject53:
        """Import events (synchronous)

        Synchronous variant of :meth:`import_events`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.import_events(
                calendar_id=calendar_id,
                grant_id=grant_id,
                limit=limit,
                page_token=page_token,
                start=start,
                end=end,
                select=select,
                recurrence_mode=recurrence_mode,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def import_events_sync_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        limit: Annotated[Optional[Annotated[int, Field(le=500, strict=True)]], Field(description="Specifies the maximum number of events Nylas returns in a single page of results. The actual number of events Nylas returns might be lower than this limit, even if other events match your query parameters.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        recurrence_mode: Annotated[Optional[StrictStr], Field(description="Supported for Google, Microsoft Graph, iCloud, and Exchange (EWS). Choose a consistent Import Events recurrence representation across providers:  - `expanded`: Returns active individual occurrences and single events in the requested window,   including edited occurrences, without series parents or recurrence rules. Cancelled records   are excluded. Reconcile deletions only after fetching every page of the same window snapshot. - `series`: Returns series parents with recurrence rules and relevant overrides instead of   ordinary occurrences. Parents can start outside the requested window. Collect all pages and   merge exclusions using `master_event_id` and `original_start_time` before expanding a series.   Google series mode requires calendar permissions to read event details, not just free/busy.  Omit this parameter to preserve existing behavior: Google returns expanded results with its existing cancellation handling; Microsoft Graph, iCloud, and EWS retain their existing non-expanded series listing behavior. Import does not change the default for List Events or deprecate `expand_recurring=false`.  These modes return window snapshots, not deletion change feeds. Keep the same mode, calendar, window, limit, and field selection while paginating. A page token cannot be reused with another mode or with the parameter omitted. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation handling and snapshot reconciliation.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject53]:
        """Import events (synchronous)

        Synchronous variant of :meth:`import_events_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.import_events_with_http_info(
                calendar_id=calendar_id,
                grant_id=grant_id,
                limit=limit,
                page_token=page_token,
                start=start,
                end=end,
                select=select,
                recurrence_mode=recurrence_mode,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def import_events_sync_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        limit: Annotated[Optional[Annotated[int, Field(le=500, strict=True)]], Field(description="Specifies the maximum number of events Nylas returns in a single page of results. The actual number of events Nylas returns might be lower than this limit, even if other events match your query parameters.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Filter for events that start at or after the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that start at 9:00a.m., and the calendar includes an event that runs from 8:30–9:30a.m., Nylas returns that event.  Defaults to the time that you make the request.  The `start` value cannot be later than `end`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Filter for events that end at or before the specified time, in seconds using the Unix timestamp format. For example, if you filter for events that end at 5:00p.m., and the calendar includes an event that runs from 4:30–5:30p.m., Nylas returns that event.  Defaults to one month from the time you make the request.  The `end` value cannot be earlier than `start`. For iCloud accounts, the difference between `start` and `end` can't be greater than one year.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        recurrence_mode: Annotated[Optional[StrictStr], Field(description="Supported for Google, Microsoft Graph, iCloud, and Exchange (EWS). Choose a consistent Import Events recurrence representation across providers:  - `expanded`: Returns active individual occurrences and single events in the requested window,   including edited occurrences, without series parents or recurrence rules. Cancelled records   are excluded. Reconcile deletions only after fetching every page of the same window snapshot. - `series`: Returns series parents with recurrence rules and relevant overrides instead of   ordinary occurrences. Parents can start outside the requested window. Collect all pages and   merge exclusions using `master_event_id` and `original_start_time` before expanding a series.   Google series mode requires calendar permissions to read event details, not just free/busy.  Omit this parameter to preserve existing behavior: Google returns expanded results with its existing cancellation handling; Microsoft Graph, iCloud, and EWS retain their existing non-expanded series listing behavior. Import does not change the default for List Events or deprecate `expand_recurring=false`.  These modes return window snapshots, not deletion change feeds. Keep the same mode, calendar, window, limit, and field selection while paginating. A page token cannot be reused with another mode or with the parameter omitted. See [Import recurrence modes](/docs/v3/calendar/recurring-events/#import-recurrence-modes) for cancellation handling and snapshot reconciliation.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Import events (synchronous)

        Synchronous variant of :meth:`import_events_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.import_events_without_preload_content(
                calendar_id=calendar_id,
                grant_id=grant_id,
                limit=limit,
                page_token=page_token,
                start=start,
                end=end,
                select=select,
                recurrence_mode=recurrence_mode,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _import_events_serialize(
        self,
        calendar_id,
        grant_id,
        limit,
        page_token,
        start,
        end,
        select,
        recurrence_mode,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        # process the query parameters
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        if page_token is not None:
            
            _query_params.append(('page_token', page_token))
            
        if calendar_id is not None:
            
            _query_params.append(('calendar_id', calendar_id))
            
        if start is not None:
            
            _query_params.append(('start', start))
            
        if end is not None:
            
            _query_params.append(('end', end))
            
        if select is not None:
            
            _query_params.append(('select', select))
            
        if recurrence_mode is not None:
            
            _query_params.append(('recurrence_mode', recurrence_mode))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/grants/{grant_id}/events/import',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def put_events_id(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_update: Optional[EventUpdate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject54:
        """Update an event

        Updates the specified event, conference, or metadata.  When you make a `PUT` request, Nylas replaces all data in the nested object with the information included in your request. For more information, see [Updating objects](/docs/reference/api/#updating-objects).  ### Limitations  Nylas handles updating and deleting events similarly to other endpoints, with the following restrictions:  - You can't update events where `read_only` is `true`. - You can't update events where the parent calendar's `read_only` field is `true`.

        :param calendar_id: The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param notify_participants: When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.
        :type notify_participants: bool
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param event_update:
        :type event_update: EventUpdate
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._put_events_id_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            select=select,
            notify_participants=notify_participants,
            tentative_as_busy=tentative_as_busy,
            event_update=event_update,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject54",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def put_events_id_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_update: Optional[EventUpdate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject54]:
        """Update an event

        Updates the specified event, conference, or metadata.  When you make a `PUT` request, Nylas replaces all data in the nested object with the information included in your request. For more information, see [Updating objects](/docs/reference/api/#updating-objects).  ### Limitations  Nylas handles updating and deleting events similarly to other endpoints, with the following restrictions:  - You can't update events where `read_only` is `true`. - You can't update events where the parent calendar's `read_only` field is `true`.

        :param calendar_id: The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param notify_participants: When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.
        :type notify_participants: bool
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param event_update:
        :type event_update: EventUpdate
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._put_events_id_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            select=select,
            notify_participants=notify_participants,
            tentative_as_busy=tentative_as_busy,
            event_update=event_update,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject54",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def put_events_id_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_update: Optional[EventUpdate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Update an event

        Updates the specified event, conference, or metadata.  When you make a `PUT` request, Nylas replaces all data in the nested object with the information included in your request. For more information, see [Updating objects](/docs/reference/api/#updating-objects).  ### Limitations  Nylas handles updating and deleting events similarly to other endpoints, with the following restrictions:  - You can't update events where `read_only` is `true`. - You can't update events where the parent calendar's `read_only` field is `true`.

        :param calendar_id: The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param notify_participants: When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.
        :type notify_participants: bool
        :param tentative_as_busy: (Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.
        :type tentative_as_busy: bool
        :param event_update:
        :type event_update: EventUpdate
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._put_events_id_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            select=select,
            notify_participants=notify_participants,
            tentative_as_busy=tentative_as_busy,
            event_update=event_update,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject54",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def put_events_id_sync(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_update: Optional[EventUpdate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject54:
        """Update an event (synchronous)

        Synchronous variant of :meth:`put_events_id`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.put_events_id(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                select=select,
                notify_participants=notify_participants,
                tentative_as_busy=tentative_as_busy,
                event_update=event_update,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def put_events_id_sync_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_update: Optional[EventUpdate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject54]:
        """Update an event (synchronous)

        Synchronous variant of :meth:`put_events_id_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.put_events_id_with_http_info(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                select=select,
                notify_participants=notify_participants,
                tentative_as_busy=tentative_as_busy,
                event_update=event_update,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def put_events_id_sync_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="The calendar ID of the event.  For Microsoft, we do not validate whether the given calendar ID matches the real calendar ID of the event. This is due to a limitation of the Microsoft Graph API.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        notify_participants: Annotated[Optional[StrictBool], Field(description="When `true`, the provider emails participants about the change. Set to `false` to make the change without notifying participants.  Microsoft returns a `400` error for `notify_participants=false`. iCloud ignores the setting and always notifies participants.")] = None,
        tentative_as_busy: Annotated[Optional[StrictBool], Field(description="(Microsoft and EWS only) When `true`, Nylas treats tentative events as busy.")] = None,
        event_update: Optional[EventUpdate] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Update an event (synchronous)

        Synchronous variant of :meth:`put_events_id_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.put_events_id_without_preload_content(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                select=select,
                notify_participants=notify_participants,
                tentative_as_busy=tentative_as_busy,
                event_update=event_update,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _put_events_id_serialize(
        self,
        calendar_id,
        grant_id,
        event_id,
        select,
        notify_participants,
        tentative_as_busy,
        event_update,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        if event_id is not None:
            _path_params['event_id'] = event_id
        # process the query parameters
        if calendar_id is not None:
            
            _query_params.append(('calendar_id', calendar_id))
            
        if select is not None:
            
            _query_params.append(('select', select))
            
        if notify_participants is not None:
            
            _query_params.append(('notify_participants', notify_participants))
            
        if tentative_as_busy is not None:
            
            _query_params.append(('tentative_as_busy', tentative_as_busy))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter
        if event_update is not None:
            _body_params = event_update


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )

        # set the HTTP header `Content-Type`
        if _content_type:
            self.api_client._set_header(_header_params, 'Content-Type', _content_type)
        else:
            _default_content_type = (
                self.api_client.select_header_content_type(
                    [
                        'application/json'
                    ]
                )
            )
            if _default_content_type is not None:
                self.api_client._set_header(_header_params, 'Content-Type', _default_content_type)

        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='PUT',
            resource_path='/v3/grants/{grant_id}/events/{event_id}',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def send_rsvp(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        skip_nylas_email: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas does not send the RSVP email to the event organizer.")] = None,
        event_send_rsvp: Optional[EventSendRsvp] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject56:
        """Send RSVP

        (Supported for Google, Microsoft, EWS, and Agent Account grants only) Sends a response to an event that you're added to as a participant. You can't directly update events as a participant.  For most events on EWS, if you decline the event by sending a \"no\" RSVP response, it's removed from your calendar. If an EWS administrator disabled the option to remove declined events from calendars, the event remains on the calendar with the \"no\" RSVP status.  Due to a provider limitation, Microsoft Graph might not update the event status properly.  Google allows the meeting organizer to reply \"yes\", \"maybe\", and \"no\" to event invitations. However, other providers do not allow meeting organizers to reply to their own event.  Nylas sends calendar RSVPs to the event organizer as email updates. This can duplicate the RSVP email sent by the calendar provider. If you want to stop Nylas from sending the RSVP email,  you can set the `skip_nylas_email` field to `true` in the query parameters.  If your application does not implement the [scopes that allow you to send messages](/docs/dev-guide/scopes/#email-api-scopes), Nylas updates the RSVP for the event and returns a `200` with an error message. Event participants on the same provider will see the update, but participants on other providers will not.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param skip_nylas_email: When `true`, Nylas does not send the RSVP email to the event organizer.
        :type skip_nylas_email: bool
        :param event_send_rsvp:
        :type event_send_rsvp: EventSendRsvp
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._send_rsvp_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            skip_nylas_email=skip_nylas_email,
            event_send_rsvp=event_send_rsvp,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject56",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def send_rsvp_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        skip_nylas_email: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas does not send the RSVP email to the event organizer.")] = None,
        event_send_rsvp: Optional[EventSendRsvp] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject56]:
        """Send RSVP

        (Supported for Google, Microsoft, EWS, and Agent Account grants only) Sends a response to an event that you're added to as a participant. You can't directly update events as a participant.  For most events on EWS, if you decline the event by sending a \"no\" RSVP response, it's removed from your calendar. If an EWS administrator disabled the option to remove declined events from calendars, the event remains on the calendar with the \"no\" RSVP status.  Due to a provider limitation, Microsoft Graph might not update the event status properly.  Google allows the meeting organizer to reply \"yes\", \"maybe\", and \"no\" to event invitations. However, other providers do not allow meeting organizers to reply to their own event.  Nylas sends calendar RSVPs to the event organizer as email updates. This can duplicate the RSVP email sent by the calendar provider. If you want to stop Nylas from sending the RSVP email,  you can set the `skip_nylas_email` field to `true` in the query parameters.  If your application does not implement the [scopes that allow you to send messages](/docs/dev-guide/scopes/#email-api-scopes), Nylas updates the RSVP for the event and returns a `200` with an error message. Event participants on the same provider will see the update, but participants on other providers will not.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param skip_nylas_email: When `true`, Nylas does not send the RSVP email to the event organizer.
        :type skip_nylas_email: bool
        :param event_send_rsvp:
        :type event_send_rsvp: EventSendRsvp
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._send_rsvp_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            skip_nylas_email=skip_nylas_email,
            event_send_rsvp=event_send_rsvp,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject56",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def send_rsvp_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        skip_nylas_email: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas does not send the RSVP email to the event organizer.")] = None,
        event_send_rsvp: Optional[EventSendRsvp] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Send RSVP

        (Supported for Google, Microsoft, EWS, and Agent Account grants only) Sends a response to an event that you're added to as a participant. You can't directly update events as a participant.  For most events on EWS, if you decline the event by sending a \"no\" RSVP response, it's removed from your calendar. If an EWS administrator disabled the option to remove declined events from calendars, the event remains on the calendar with the \"no\" RSVP status.  Due to a provider limitation, Microsoft Graph might not update the event status properly.  Google allows the meeting organizer to reply \"yes\", \"maybe\", and \"no\" to event invitations. However, other providers do not allow meeting organizers to reply to their own event.  Nylas sends calendar RSVPs to the event organizer as email updates. This can duplicate the RSVP email sent by the calendar provider. If you want to stop Nylas from sending the RSVP email,  you can set the `skip_nylas_email` field to `true` in the query parameters.  If your application does not implement the [scopes that allow you to send messages](/docs/dev-guide/scopes/#email-api-scopes), Nylas updates the RSVP for the event and returns a `200` with an error message. Event participants on the same provider will see the update, but participants on other providers will not.

        :param calendar_id: Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error. (required)
        :type calendar_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param event_id: ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type event_id: str
        :param skip_nylas_email: When `true`, Nylas does not send the RSVP email to the event organizer.
        :type skip_nylas_email: bool
        :param event_send_rsvp:
        :type event_send_rsvp: EventSendRsvp
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._send_rsvp_serialize(
            calendar_id=calendar_id,
            grant_id=grant_id,
            event_id=event_id,
            skip_nylas_email=skip_nylas_email,
            event_send_rsvp=event_send_rsvp,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject56",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def send_rsvp_sync(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        skip_nylas_email: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas does not send the RSVP email to the event organizer.")] = None,
        event_send_rsvp: Optional[EventSendRsvp] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject56:
        """Send RSVP (synchronous)

        Synchronous variant of :meth:`send_rsvp`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.send_rsvp(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                skip_nylas_email=skip_nylas_email,
                event_send_rsvp=event_send_rsvp,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def send_rsvp_sync_with_http_info(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        skip_nylas_email: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas does not send the RSVP email to the event organizer.")] = None,
        event_send_rsvp: Optional[EventSendRsvp] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject56]:
        """Send RSVP (synchronous)

        Synchronous variant of :meth:`send_rsvp_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.send_rsvp_with_http_info(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                skip_nylas_email=skip_nylas_email,
                event_send_rsvp=event_send_rsvp,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def send_rsvp_sync_without_preload_content(
        self,
        calendar_id: Annotated[StrictStr, Field(description="Filter for the specified calendar ID.  (Not supported for iCloud) You can use `primary` to query the user's primary calendar.  For an [Agent Account](/docs/v3/agent-accounts/calendars/#address-the-primary-calendar-in-calendar_id), you can also pass the account's own email address, in any letter case, to query its primary calendar. Any other email address returns a `400` error.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        event_id: Annotated[StrictStr, Field(description="ID of the event to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        skip_nylas_email: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas does not send the RSVP email to the event organizer.")] = None,
        event_send_rsvp: Optional[EventSendRsvp] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Send RSVP (synchronous)

        Synchronous variant of :meth:`send_rsvp_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.send_rsvp_without_preload_content(
                calendar_id=calendar_id,
                grant_id=grant_id,
                event_id=event_id,
                skip_nylas_email=skip_nylas_email,
                event_send_rsvp=event_send_rsvp,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _send_rsvp_serialize(
        self,
        calendar_id,
        grant_id,
        event_id,
        skip_nylas_email,
        event_send_rsvp,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        if event_id is not None:
            _path_params['event_id'] = event_id
        # process the query parameters
        if calendar_id is not None:
            
            _query_params.append(('calendar_id', calendar_id))
            
        if skip_nylas_email is not None:
            
            _query_params.append(('skip_nylas_email', skip_nylas_email))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter
        if event_send_rsvp is not None:
            _body_params = event_send_rsvp


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )

        # set the HTTP header `Content-Type`
        if _content_type:
            self.api_client._set_header(_header_params, 'Content-Type', _content_type)
        else:
            _default_content_type = (
                self.api_client.select_header_content_type(
                    [
                        'application/json'
                    ]
                )
            )
            if _default_content_type is not None:
                self.api_client._set_header(_header_params, 'Content-Type', _default_content_type)

        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='POST',
            resource_path='/v3/grants/{grant_id}/events/{event_id}/send-rsvp',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )


