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

from datetime import date
from pydantic import Field, StrictInt, StrictStr, field_validator
from typing import List, Optional
from typing_extensions import Annotated
from nylas_python_sdk.models.get_message_send_events200_response import GetMessageSendEvents200Response
from nylas_python_sdk.models.get_send_breakdown200_response import GetSendBreakdown200Response
from nylas_python_sdk.models.get_send_event200_response import GetSendEvent200Response
from nylas_python_sdk.models.get_send_summary200_response import GetSendSummary200Response
from nylas_python_sdk.models.get_send_timeseries200_response import GetSendTimeseries200Response
from nylas_python_sdk.models.list_send_events200_response import ListSendEvents200Response

from nylas_python_sdk.api_client import ApiClient, RequestSerialized
from nylas_python_sdk.api_response import ApiResponse
from nylas_python_sdk.rest import RESTResponseType
from nylas_python_sdk.sync_helper import run_sync


class SendEventsApi:
    """NOTE: This class is auto generated by OpenAPI Generator
    Ref: https://openapi-generator.tech

    Do not edit the class manually.
    """

    def __init__(self, api_client=None) -> None:
        if api_client is None:
            api_client = ApiClient.get_default()
        self.api_client = api_client


    @validate_call
    async def get_message_send_events(
        self,
        message_id: Annotated[str, Field(strict=True, max_length=512, description="The ID of the message. Percent-encode it in the path.")],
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
    ) -> GetMessageSendEvents200Response:
        """Return a message's delivery status

        Returns the delivery timeline of one message for each of its recipients: when Nylas accepted it, and whether it was delivered, bounced, marked as spam, or rejected. Use it to check whether a message reached a recipient and, if it didn't, why. Covers messages sent in the last 90 days.

        :param message_id: The ID of the message. Percent-encode it in the path. (required)
        :type message_id: str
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

        _param = self._get_message_send_events_serialize(
            message_id=message_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetMessageSendEvents200Response",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
            '404': "ErrorSchema",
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
    async def get_message_send_events_with_http_info(
        self,
        message_id: Annotated[str, Field(strict=True, max_length=512, description="The ID of the message. Percent-encode it in the path.")],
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
    ) -> ApiResponse[GetMessageSendEvents200Response]:
        """Return a message's delivery status

        Returns the delivery timeline of one message for each of its recipients: when Nylas accepted it, and whether it was delivered, bounced, marked as spam, or rejected. Use it to check whether a message reached a recipient and, if it didn't, why. Covers messages sent in the last 90 days.

        :param message_id: The ID of the message. Percent-encode it in the path. (required)
        :type message_id: str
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

        _param = self._get_message_send_events_serialize(
            message_id=message_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetMessageSendEvents200Response",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
            '404': "ErrorSchema",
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
    async def get_message_send_events_without_preload_content(
        self,
        message_id: Annotated[str, Field(strict=True, max_length=512, description="The ID of the message. Percent-encode it in the path.")],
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
        """Return a message's delivery status

        Returns the delivery timeline of one message for each of its recipients: when Nylas accepted it, and whether it was delivered, bounced, marked as spam, or rejected. Use it to check whether a message reached a recipient and, if it didn't, why. Covers messages sent in the last 90 days.

        :param message_id: The ID of the message. Percent-encode it in the path. (required)
        :type message_id: str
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

        _param = self._get_message_send_events_serialize(
            message_id=message_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetMessageSendEvents200Response",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
            '404': "ErrorSchema",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_message_send_events_sync(
        self,
        message_id: Annotated[str, Field(strict=True, max_length=512, description="The ID of the message. Percent-encode it in the path.")],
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
    ) -> GetMessageSendEvents200Response:
        """Return a message's delivery status (synchronous)

        Synchronous variant of :meth:`get_message_send_events`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_message_send_events(
                message_id=message_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_message_send_events_sync_with_http_info(
        self,
        message_id: Annotated[str, Field(strict=True, max_length=512, description="The ID of the message. Percent-encode it in the path.")],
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
    ) -> ApiResponse[GetMessageSendEvents200Response]:
        """Return a message's delivery status (synchronous)

        Synchronous variant of :meth:`get_message_send_events_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_message_send_events_with_http_info(
                message_id=message_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_message_send_events_sync_without_preload_content(
        self,
        message_id: Annotated[str, Field(strict=True, max_length=512, description="The ID of the message. Percent-encode it in the path.")],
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
        """Return a message's delivery status (synchronous)

        Synchronous variant of :meth:`get_message_send_events_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_message_send_events_without_preload_content(
                message_id=message_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_message_send_events_serialize(
        self,
        message_id,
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
        if message_id is not None:
            _path_params['message_id'] = message_id
        # process the query parameters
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
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/activity/send/messages/{message_id}',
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
    async def get_send_breakdown(
        self,
        group_by: Annotated[Optional[StrictStr], Field(description="What to group by. `agent_account` groups by the sender email address. `recipient_domain` covers the last 90 days at most.")] = None,
        sort: Annotated[Optional[StrictStr], Field(description="The sort order, as `<key>:<asc|desc>`. The key is one of `key`, `sent`, `delivery_rate`, `bounce_rate`, or `complaint_rate`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=100, strict=True, ge=1)]], Field(description="The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key `(others)`.")] = None,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
    ) -> GetSendBreakdown200Response:
        """Return send metrics by domain or sender

        Returns send counts and rates grouped by sending domain, sender address, or recipient domain. Use it to find which of your domains or Agent Accounts has the highest bounce rate, or which mailbox provider is rejecting your mail. Rows are sorted by sent volume by default.

        :param group_by: What to group by. `agent_account` groups by the sender email address. `recipient_domain` covers the last 90 days at most.
        :type group_by: str
        :param sort: The sort order, as `<key>:<asc|desc>`. The key is one of `key`, `sent`, `delivery_rate`, `bounce_rate`, or `complaint_rate`.
        :type sort: str
        :param limit: The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key `(others)`.
        :type limit: int
        :param start: The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.
        :type start: date
        :param end: The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.
        :type end: date
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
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

        _param = self._get_send_breakdown_serialize(
            group_by=group_by,
            sort=sort,
            limit=limit,
            start=start,
            end=end,
            sending_domain=sending_domain,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendBreakdown200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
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
    async def get_send_breakdown_with_http_info(
        self,
        group_by: Annotated[Optional[StrictStr], Field(description="What to group by. `agent_account` groups by the sender email address. `recipient_domain` covers the last 90 days at most.")] = None,
        sort: Annotated[Optional[StrictStr], Field(description="The sort order, as `<key>:<asc|desc>`. The key is one of `key`, `sent`, `delivery_rate`, `bounce_rate`, or `complaint_rate`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=100, strict=True, ge=1)]], Field(description="The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key `(others)`.")] = None,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
    ) -> ApiResponse[GetSendBreakdown200Response]:
        """Return send metrics by domain or sender

        Returns send counts and rates grouped by sending domain, sender address, or recipient domain. Use it to find which of your domains or Agent Accounts has the highest bounce rate, or which mailbox provider is rejecting your mail. Rows are sorted by sent volume by default.

        :param group_by: What to group by. `agent_account` groups by the sender email address. `recipient_domain` covers the last 90 days at most.
        :type group_by: str
        :param sort: The sort order, as `<key>:<asc|desc>`. The key is one of `key`, `sent`, `delivery_rate`, `bounce_rate`, or `complaint_rate`.
        :type sort: str
        :param limit: The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key `(others)`.
        :type limit: int
        :param start: The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.
        :type start: date
        :param end: The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.
        :type end: date
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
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

        _param = self._get_send_breakdown_serialize(
            group_by=group_by,
            sort=sort,
            limit=limit,
            start=start,
            end=end,
            sending_domain=sending_domain,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendBreakdown200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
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
    async def get_send_breakdown_without_preload_content(
        self,
        group_by: Annotated[Optional[StrictStr], Field(description="What to group by. `agent_account` groups by the sender email address. `recipient_domain` covers the last 90 days at most.")] = None,
        sort: Annotated[Optional[StrictStr], Field(description="The sort order, as `<key>:<asc|desc>`. The key is one of `key`, `sent`, `delivery_rate`, `bounce_rate`, or `complaint_rate`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=100, strict=True, ge=1)]], Field(description="The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key `(others)`.")] = None,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
        """Return send metrics by domain or sender

        Returns send counts and rates grouped by sending domain, sender address, or recipient domain. Use it to find which of your domains or Agent Accounts has the highest bounce rate, or which mailbox provider is rejecting your mail. Rows are sorted by sent volume by default.

        :param group_by: What to group by. `agent_account` groups by the sender email address. `recipient_domain` covers the last 90 days at most.
        :type group_by: str
        :param sort: The sort order, as `<key>:<asc|desc>`. The key is one of `key`, `sent`, `delivery_rate`, `bounce_rate`, or `complaint_rate`.
        :type sort: str
        :param limit: The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key `(others)`.
        :type limit: int
        :param start: The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.
        :type start: date
        :param end: The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.
        :type end: date
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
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

        _param = self._get_send_breakdown_serialize(
            group_by=group_by,
            sort=sort,
            limit=limit,
            start=start,
            end=end,
            sending_domain=sending_domain,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendBreakdown200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_send_breakdown_sync(
        self,
        group_by: Annotated[Optional[StrictStr], Field(description="What to group by. `agent_account` groups by the sender email address. `recipient_domain` covers the last 90 days at most.")] = None,
        sort: Annotated[Optional[StrictStr], Field(description="The sort order, as `<key>:<asc|desc>`. The key is one of `key`, `sent`, `delivery_rate`, `bounce_rate`, or `complaint_rate`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=100, strict=True, ge=1)]], Field(description="The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key `(others)`.")] = None,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
    ) -> GetSendBreakdown200Response:
        """Return send metrics by domain or sender (synchronous)

        Synchronous variant of :meth:`get_send_breakdown`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_breakdown(
                group_by=group_by,
                sort=sort,
                limit=limit,
                start=start,
                end=end,
                sending_domain=sending_domain,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_send_breakdown_sync_with_http_info(
        self,
        group_by: Annotated[Optional[StrictStr], Field(description="What to group by. `agent_account` groups by the sender email address. `recipient_domain` covers the last 90 days at most.")] = None,
        sort: Annotated[Optional[StrictStr], Field(description="The sort order, as `<key>:<asc|desc>`. The key is one of `key`, `sent`, `delivery_rate`, `bounce_rate`, or `complaint_rate`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=100, strict=True, ge=1)]], Field(description="The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key `(others)`.")] = None,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
    ) -> ApiResponse[GetSendBreakdown200Response]:
        """Return send metrics by domain or sender (synchronous)

        Synchronous variant of :meth:`get_send_breakdown_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_breakdown_with_http_info(
                group_by=group_by,
                sort=sort,
                limit=limit,
                start=start,
                end=end,
                sending_domain=sending_domain,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_send_breakdown_sync_without_preload_content(
        self,
        group_by: Annotated[Optional[StrictStr], Field(description="What to group by. `agent_account` groups by the sender email address. `recipient_domain` covers the last 90 days at most.")] = None,
        sort: Annotated[Optional[StrictStr], Field(description="The sort order, as `<key>:<asc|desc>`. The key is one of `key`, `sent`, `delivery_rate`, `bounce_rate`, or `complaint_rate`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=100, strict=True, ge=1)]], Field(description="The maximum number of rows to return. When there are more groups, the rest are combined into one final row with the key `(others)`.")] = None,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
        """Return send metrics by domain or sender (synchronous)

        Synchronous variant of :meth:`get_send_breakdown_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_breakdown_without_preload_content(
                group_by=group_by,
                sort=sort,
                limit=limit,
                start=start,
                end=end,
                sending_domain=sending_domain,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_send_breakdown_serialize(
        self,
        group_by,
        sort,
        limit,
        start,
        end,
        sending_domain,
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
        # process the query parameters
        if group_by is not None:
            
            _query_params.append(('group_by', group_by))
            
        if sort is not None:
            
            _query_params.append(('sort', sort))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        if start is not None:
            if isinstance(start, date):
                _query_params.append(
                    (
                        'start',
                        start.strftime(
                            self.api_client.configuration.date_format
                        )
                    )
                )
            else:
                _query_params.append(('start', start))
            
        if end is not None:
            if isinstance(end, date):
                _query_params.append(
                    (
                        'end',
                        end.strftime(
                            self.api_client.configuration.date_format
                        )
                    )
                )
            else:
                _query_params.append(('end', end))
            
        if sending_domain is not None:
            
            _query_params.append(('sending_domain', sending_domain))
            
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
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/metrics/send',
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
    async def get_send_event(
        self,
        event_id: Annotated[str, Field(strict=True, description="The ID of the event, as returned in the event's `id` field.")],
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
    ) -> GetSendEvent200Response:
        """Return a send event

        Returns one send event by its ID, such as an event you received earlier from the list endpoint.

        :param event_id: The ID of the event, as returned in the event's `id` field. (required)
        :type event_id: str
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

        _param = self._get_send_event_serialize(
            event_id=event_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendEvent200Response",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
            '404': "ErrorSchema",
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
    async def get_send_event_with_http_info(
        self,
        event_id: Annotated[str, Field(strict=True, description="The ID of the event, as returned in the event's `id` field.")],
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
    ) -> ApiResponse[GetSendEvent200Response]:
        """Return a send event

        Returns one send event by its ID, such as an event you received earlier from the list endpoint.

        :param event_id: The ID of the event, as returned in the event's `id` field. (required)
        :type event_id: str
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

        _param = self._get_send_event_serialize(
            event_id=event_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendEvent200Response",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
            '404': "ErrorSchema",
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
    async def get_send_event_without_preload_content(
        self,
        event_id: Annotated[str, Field(strict=True, description="The ID of the event, as returned in the event's `id` field.")],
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
        """Return a send event

        Returns one send event by its ID, such as an event you received earlier from the list endpoint.

        :param event_id: The ID of the event, as returned in the event's `id` field. (required)
        :type event_id: str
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

        _param = self._get_send_event_serialize(
            event_id=event_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendEvent200Response",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
            '404': "ErrorSchema",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_send_event_sync(
        self,
        event_id: Annotated[str, Field(strict=True, description="The ID of the event, as returned in the event's `id` field.")],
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
    ) -> GetSendEvent200Response:
        """Return a send event (synchronous)

        Synchronous variant of :meth:`get_send_event`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_event(
                event_id=event_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_send_event_sync_with_http_info(
        self,
        event_id: Annotated[str, Field(strict=True, description="The ID of the event, as returned in the event's `id` field.")],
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
    ) -> ApiResponse[GetSendEvent200Response]:
        """Return a send event (synchronous)

        Synchronous variant of :meth:`get_send_event_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_event_with_http_info(
                event_id=event_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_send_event_sync_without_preload_content(
        self,
        event_id: Annotated[str, Field(strict=True, description="The ID of the event, as returned in the event's `id` field.")],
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
        """Return a send event (synchronous)

        Synchronous variant of :meth:`get_send_event_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_event_without_preload_content(
                event_id=event_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_send_event_serialize(
        self,
        event_id,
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
        if event_id is not None:
            _path_params['event_id'] = event_id
        # process the query parameters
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
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/activity/send/{event_id}',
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
    async def get_send_summary(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
    ) -> GetSendSummary200Response:
        """Return a sending health summary

        Returns your delivery, bounce, and complaint rates for a date window, compared with the previous window of the same length, plus an overall health grade for the last 7 days. When health is `at_risk` or `critical`, `findings` points to the likely cause, such as one recipient domain bouncing most of your mail, and gives you a filter for the events behind it.  Messages count on the day they were sent, so the rates for recent days can still change as delivery results arrive.

        :param start: The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.
        :type start: date
        :param end: The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.
        :type end: date
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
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

        _param = self._get_send_summary_serialize(
            start=start,
            end=end,
            sending_domain=sending_domain,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendSummary200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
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
    async def get_send_summary_with_http_info(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
    ) -> ApiResponse[GetSendSummary200Response]:
        """Return a sending health summary

        Returns your delivery, bounce, and complaint rates for a date window, compared with the previous window of the same length, plus an overall health grade for the last 7 days. When health is `at_risk` or `critical`, `findings` points to the likely cause, such as one recipient domain bouncing most of your mail, and gives you a filter for the events behind it.  Messages count on the day they were sent, so the rates for recent days can still change as delivery results arrive.

        :param start: The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.
        :type start: date
        :param end: The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.
        :type end: date
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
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

        _param = self._get_send_summary_serialize(
            start=start,
            end=end,
            sending_domain=sending_domain,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendSummary200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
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
    async def get_send_summary_without_preload_content(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
        """Return a sending health summary

        Returns your delivery, bounce, and complaint rates for a date window, compared with the previous window of the same length, plus an overall health grade for the last 7 days. When health is `at_risk` or `critical`, `findings` points to the likely cause, such as one recipient domain bouncing most of your mail, and gives you a filter for the events behind it.  Messages count on the day they were sent, so the rates for recent days can still change as delivery results arrive.

        :param start: The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.
        :type start: date
        :param end: The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.
        :type end: date
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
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

        _param = self._get_send_summary_serialize(
            start=start,
            end=end,
            sending_domain=sending_domain,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendSummary200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_send_summary_sync(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
    ) -> GetSendSummary200Response:
        """Return a sending health summary (synchronous)

        Synchronous variant of :meth:`get_send_summary`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_summary(
                start=start,
                end=end,
                sending_domain=sending_domain,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_send_summary_sync_with_http_info(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
    ) -> ApiResponse[GetSendSummary200Response]:
        """Return a sending health summary (synchronous)

        Synchronous variant of :meth:`get_send_summary_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_summary_with_http_info(
                start=start,
                end=end,
                sending_domain=sending_domain,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_send_summary_sync_without_preload_content(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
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
        """Return a sending health summary (synchronous)

        Synchronous variant of :meth:`get_send_summary_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_summary_without_preload_content(
                start=start,
                end=end,
                sending_domain=sending_domain,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_send_summary_serialize(
        self,
        start,
        end,
        sending_domain,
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
        # process the query parameters
        if start is not None:
            if isinstance(start, date):
                _query_params.append(
                    (
                        'start',
                        start.strftime(
                            self.api_client.configuration.date_format
                        )
                    )
                )
            else:
                _query_params.append(('start', start))
            
        if end is not None:
            if isinstance(end, date):
                _query_params.append(
                    (
                        'end',
                        end.strftime(
                            self.api_client.configuration.date_format
                        )
                    )
                )
            else:
                _query_params.append(('end', end))
            
        if sending_domain is not None:
            
            _query_params.append(('sending_domain', sending_domain))
            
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
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/metrics/send/summary',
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
    async def get_send_timeseries(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        granularity: Annotated[Optional[StrictStr], Field(description="The size of each time bucket. `auto` picks `day` for windows up to 21 days, `week` for windows up to 92 days, and `month` for longer windows. Weeks start on Monday.")] = None,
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
    ) -> GetSendTimeseries200Response:
        """Return send metrics over time

        Returns sent, delivered, bounced, and complaint counts with bounce and complaint rates, bucketed by day, week, or month. Use it to chart how your sending changes over a date range and to spot the day a problem started. A window can cover up to 365 days.

        :param start: The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.
        :type start: date
        :param end: The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.
        :type end: date
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
        :param granularity: The size of each time bucket. `auto` picks `day` for windows up to 21 days, `week` for windows up to 92 days, and `month` for longer windows. Weeks start on Monday.
        :type granularity: str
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

        _param = self._get_send_timeseries_serialize(
            start=start,
            end=end,
            sending_domain=sending_domain,
            granularity=granularity,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendTimeseries200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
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
    async def get_send_timeseries_with_http_info(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        granularity: Annotated[Optional[StrictStr], Field(description="The size of each time bucket. `auto` picks `day` for windows up to 21 days, `week` for windows up to 92 days, and `month` for longer windows. Weeks start on Monday.")] = None,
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
    ) -> ApiResponse[GetSendTimeseries200Response]:
        """Return send metrics over time

        Returns sent, delivered, bounced, and complaint counts with bounce and complaint rates, bucketed by day, week, or month. Use it to chart how your sending changes over a date range and to spot the day a problem started. A window can cover up to 365 days.

        :param start: The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.
        :type start: date
        :param end: The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.
        :type end: date
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
        :param granularity: The size of each time bucket. `auto` picks `day` for windows up to 21 days, `week` for windows up to 92 days, and `month` for longer windows. Weeks start on Monday.
        :type granularity: str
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

        _param = self._get_send_timeseries_serialize(
            start=start,
            end=end,
            sending_domain=sending_domain,
            granularity=granularity,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendTimeseries200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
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
    async def get_send_timeseries_without_preload_content(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        granularity: Annotated[Optional[StrictStr], Field(description="The size of each time bucket. `auto` picks `day` for windows up to 21 days, `week` for windows up to 92 days, and `month` for longer windows. Weeks start on Monday.")] = None,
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
        """Return send metrics over time

        Returns sent, delivered, bounced, and complaint counts with bounce and complaint rates, bucketed by day, week, or month. Use it to chart how your sending changes over a date range and to spot the day a problem started. A window can cover up to 365 days.

        :param start: The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.
        :type start: date
        :param end: The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.
        :type end: date
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
        :param granularity: The size of each time bucket. `auto` picks `day` for windows up to 21 days, `week` for windows up to 92 days, and `month` for longer windows. Weeks start on Monday.
        :type granularity: str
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

        _param = self._get_send_timeseries_serialize(
            start=start,
            end=end,
            sending_domain=sending_domain,
            granularity=granularity,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "GetSendTimeseries200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_send_timeseries_sync(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        granularity: Annotated[Optional[StrictStr], Field(description="The size of each time bucket. `auto` picks `day` for windows up to 21 days, `week` for windows up to 92 days, and `month` for longer windows. Weeks start on Monday.")] = None,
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
    ) -> GetSendTimeseries200Response:
        """Return send metrics over time (synchronous)

        Synchronous variant of :meth:`get_send_timeseries`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_timeseries(
                start=start,
                end=end,
                sending_domain=sending_domain,
                granularity=granularity,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_send_timeseries_sync_with_http_info(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        granularity: Annotated[Optional[StrictStr], Field(description="The size of each time bucket. `auto` picks `day` for windows up to 21 days, `week` for windows up to 92 days, and `month` for longer windows. Weeks start on Monday.")] = None,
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
    ) -> ApiResponse[GetSendTimeseries200Response]:
        """Return send metrics over time (synchronous)

        Synchronous variant of :meth:`get_send_timeseries_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_timeseries_with_http_info(
                start=start,
                end=end,
                sending_domain=sending_domain,
                granularity=granularity,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_send_timeseries_sync_without_preload_content(
        self,
        start: Annotated[Optional[date], Field(description="The first day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to six days before `end`, so the default window covers 7 days. A window can cover up to 365 days.")] = None,
        end: Annotated[Optional[date], Field(description="The last day of the window, as a UTC date in `YYYY-MM-DD` format. Defaults to today. Today is included as a partial day.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        granularity: Annotated[Optional[StrictStr], Field(description="The size of each time bucket. `auto` picks `day` for windows up to 21 days, `week` for windows up to 92 days, and `month` for longer windows. Weeks start on Monday.")] = None,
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
        """Return send metrics over time (synchronous)

        Synchronous variant of :meth:`get_send_timeseries_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_send_timeseries_without_preload_content(
                start=start,
                end=end,
                sending_domain=sending_domain,
                granularity=granularity,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_send_timeseries_serialize(
        self,
        start,
        end,
        sending_domain,
        granularity,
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
        # process the query parameters
        if start is not None:
            if isinstance(start, date):
                _query_params.append(
                    (
                        'start',
                        start.strftime(
                            self.api_client.configuration.date_format
                        )
                    )
                )
            else:
                _query_params.append(('start', start))
            
        if end is not None:
            if isinstance(end, date):
                _query_params.append(
                    (
                        'end',
                        end.strftime(
                            self.api_client.configuration.date_format
                        )
                    )
                )
            else:
                _query_params.append(('end', end))
            
        if sending_domain is not None:
            
            _query_params.append(('sending_domain', sending_domain))
            
        if granularity is not None:
            
            _query_params.append(('granularity', granularity))
            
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
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/metrics/send/timeseries',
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
    async def list_send_events(
        self,
        event_type: Annotated[Optional[List[StrictStr]], Field(description="Return only these event types. Repeat the parameter to include more than one.")] = None,
        bounce_class: Annotated[Optional[StrictStr], Field(description="Return only bounces of this class.")] = None,
        recipient: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for this recipient email address.")] = None,
        recipient_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only events for recipients at this domain.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        var_from: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for messages sent from this email address.")] = None,
        grant_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=36)]], Field(description="Return only events for messages sent by this Agent Account grant.")] = None,
        message_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=512)]], Field(description="Return only events for this message.")] = None,
        thread_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=64)]], Field(description="Return only events for messages in this Agent Account thread.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Return events at or after this time, as a Unix timestamp in seconds. Defaults to midnight UTC six days ago, so the default window covers the last 7 days. Activity is kept for 90 days, so an earlier value returns events from the last 90 days only.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Return events at or before this time, as a Unix timestamp in seconds. Defaults to the time of the request. Must not be earlier than `start`.")] = None,
        order: Annotated[Optional[StrictStr], Field(description="The sort order of the results by event time. `desc` returns the newest events first.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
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
    ) -> ListSendEvents200Response:
        """List send events

        Returns what happened to your messages, one event per recipient: accepted, delivered, bounced, marked as spam, or rejected. Filter by recipient, message, sender, or event type to find out why a message didn't reach someone, or to list every hard bounce from a sending domain.  Covers transactional and Agent Account sends. Events are kept for 90 days, and the default window is the last 7 days. Results are sorted by event time, newest first.  This endpoint is for looking back at events, not for real-time updates. Avoid polling it for new events. To act on each delivery outcome as it happens, use [webhook notifications](/docs/v3/agent-accounts/monitor-delivery-engagement/#use-webhooks-for-real-time-events).

        :param event_type: Return only these event types. Repeat the parameter to include more than one.
        :type event_type: List[str]
        :param bounce_class: Return only bounces of this class.
        :type bounce_class: str
        :param recipient: Return only events for this recipient email address.
        :type recipient: str
        :param recipient_domain: Return only events for recipients at this domain.
        :type recipient_domain: str
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
        :param var_from: Return only events for messages sent from this email address.
        :type var_from: str
        :param grant_id: Return only events for messages sent by this Agent Account grant.
        :type grant_id: str
        :param message_id: Return only events for this message.
        :type message_id: str
        :param thread_id: Return only events for messages in this Agent Account thread.
        :type thread_id: str
        :param start: Return events at or after this time, as a Unix timestamp in seconds. Defaults to midnight UTC six days ago, so the default window covers the last 7 days. Activity is kept for 90 days, so an earlier value returns events from the last 90 days only.
        :type start: int
        :param end: Return events at or before this time, as a Unix timestamp in seconds. Defaults to the time of the request. Must not be earlier than `start`.
        :type end: int
        :param order: The sort order of the results by event time. `desc` returns the newest events first.
        :type order: str
        :param limit: The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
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

        _param = self._list_send_events_serialize(
            event_type=event_type,
            bounce_class=bounce_class,
            recipient=recipient,
            recipient_domain=recipient_domain,
            sending_domain=sending_domain,
            var_from=var_from,
            grant_id=grant_id,
            message_id=message_id,
            thread_id=thread_id,
            start=start,
            end=end,
            order=order,
            limit=limit,
            page_token=page_token,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "ListSendEvents200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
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
    async def list_send_events_with_http_info(
        self,
        event_type: Annotated[Optional[List[StrictStr]], Field(description="Return only these event types. Repeat the parameter to include more than one.")] = None,
        bounce_class: Annotated[Optional[StrictStr], Field(description="Return only bounces of this class.")] = None,
        recipient: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for this recipient email address.")] = None,
        recipient_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only events for recipients at this domain.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        var_from: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for messages sent from this email address.")] = None,
        grant_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=36)]], Field(description="Return only events for messages sent by this Agent Account grant.")] = None,
        message_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=512)]], Field(description="Return only events for this message.")] = None,
        thread_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=64)]], Field(description="Return only events for messages in this Agent Account thread.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Return events at or after this time, as a Unix timestamp in seconds. Defaults to midnight UTC six days ago, so the default window covers the last 7 days. Activity is kept for 90 days, so an earlier value returns events from the last 90 days only.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Return events at or before this time, as a Unix timestamp in seconds. Defaults to the time of the request. Must not be earlier than `start`.")] = None,
        order: Annotated[Optional[StrictStr], Field(description="The sort order of the results by event time. `desc` returns the newest events first.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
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
    ) -> ApiResponse[ListSendEvents200Response]:
        """List send events

        Returns what happened to your messages, one event per recipient: accepted, delivered, bounced, marked as spam, or rejected. Filter by recipient, message, sender, or event type to find out why a message didn't reach someone, or to list every hard bounce from a sending domain.  Covers transactional and Agent Account sends. Events are kept for 90 days, and the default window is the last 7 days. Results are sorted by event time, newest first.  This endpoint is for looking back at events, not for real-time updates. Avoid polling it for new events. To act on each delivery outcome as it happens, use [webhook notifications](/docs/v3/agent-accounts/monitor-delivery-engagement/#use-webhooks-for-real-time-events).

        :param event_type: Return only these event types. Repeat the parameter to include more than one.
        :type event_type: List[str]
        :param bounce_class: Return only bounces of this class.
        :type bounce_class: str
        :param recipient: Return only events for this recipient email address.
        :type recipient: str
        :param recipient_domain: Return only events for recipients at this domain.
        :type recipient_domain: str
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
        :param var_from: Return only events for messages sent from this email address.
        :type var_from: str
        :param grant_id: Return only events for messages sent by this Agent Account grant.
        :type grant_id: str
        :param message_id: Return only events for this message.
        :type message_id: str
        :param thread_id: Return only events for messages in this Agent Account thread.
        :type thread_id: str
        :param start: Return events at or after this time, as a Unix timestamp in seconds. Defaults to midnight UTC six days ago, so the default window covers the last 7 days. Activity is kept for 90 days, so an earlier value returns events from the last 90 days only.
        :type start: int
        :param end: Return events at or before this time, as a Unix timestamp in seconds. Defaults to the time of the request. Must not be earlier than `start`.
        :type end: int
        :param order: The sort order of the results by event time. `desc` returns the newest events first.
        :type order: str
        :param limit: The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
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

        _param = self._list_send_events_serialize(
            event_type=event_type,
            bounce_class=bounce_class,
            recipient=recipient,
            recipient_domain=recipient_domain,
            sending_domain=sending_domain,
            var_from=var_from,
            grant_id=grant_id,
            message_id=message_id,
            thread_id=thread_id,
            start=start,
            end=end,
            order=order,
            limit=limit,
            page_token=page_token,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "ListSendEvents200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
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
    async def list_send_events_without_preload_content(
        self,
        event_type: Annotated[Optional[List[StrictStr]], Field(description="Return only these event types. Repeat the parameter to include more than one.")] = None,
        bounce_class: Annotated[Optional[StrictStr], Field(description="Return only bounces of this class.")] = None,
        recipient: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for this recipient email address.")] = None,
        recipient_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only events for recipients at this domain.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        var_from: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for messages sent from this email address.")] = None,
        grant_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=36)]], Field(description="Return only events for messages sent by this Agent Account grant.")] = None,
        message_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=512)]], Field(description="Return only events for this message.")] = None,
        thread_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=64)]], Field(description="Return only events for messages in this Agent Account thread.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Return events at or after this time, as a Unix timestamp in seconds. Defaults to midnight UTC six days ago, so the default window covers the last 7 days. Activity is kept for 90 days, so an earlier value returns events from the last 90 days only.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Return events at or before this time, as a Unix timestamp in seconds. Defaults to the time of the request. Must not be earlier than `start`.")] = None,
        order: Annotated[Optional[StrictStr], Field(description="The sort order of the results by event time. `desc` returns the newest events first.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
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
        """List send events

        Returns what happened to your messages, one event per recipient: accepted, delivered, bounced, marked as spam, or rejected. Filter by recipient, message, sender, or event type to find out why a message didn't reach someone, or to list every hard bounce from a sending domain.  Covers transactional and Agent Account sends. Events are kept for 90 days, and the default window is the last 7 days. Results are sorted by event time, newest first.  This endpoint is for looking back at events, not for real-time updates. Avoid polling it for new events. To act on each delivery outcome as it happens, use [webhook notifications](/docs/v3/agent-accounts/monitor-delivery-engagement/#use-webhooks-for-real-time-events).

        :param event_type: Return only these event types. Repeat the parameter to include more than one.
        :type event_type: List[str]
        :param bounce_class: Return only bounces of this class.
        :type bounce_class: str
        :param recipient: Return only events for this recipient email address.
        :type recipient: str
        :param recipient_domain: Return only events for recipients at this domain.
        :type recipient_domain: str
        :param sending_domain: Return only data for messages sent from this domain.
        :type sending_domain: str
        :param var_from: Return only events for messages sent from this email address.
        :type var_from: str
        :param grant_id: Return only events for messages sent by this Agent Account grant.
        :type grant_id: str
        :param message_id: Return only events for this message.
        :type message_id: str
        :param thread_id: Return only events for messages in this Agent Account thread.
        :type thread_id: str
        :param start: Return events at or after this time, as a Unix timestamp in seconds. Defaults to midnight UTC six days ago, so the default window covers the last 7 days. Activity is kept for 90 days, so an earlier value returns events from the last 90 days only.
        :type start: int
        :param end: Return events at or before this time, as a Unix timestamp in seconds. Defaults to the time of the request. Must not be earlier than `start`.
        :type end: int
        :param order: The sort order of the results by event time. `desc` returns the newest events first.
        :type order: str
        :param limit: The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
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

        _param = self._list_send_events_serialize(
            event_type=event_type,
            bounce_class=bounce_class,
            recipient=recipient,
            recipient_domain=recipient_domain,
            sending_domain=sending_domain,
            var_from=var_from,
            grant_id=grant_id,
            message_id=message_id,
            thread_id=thread_id,
            start=start,
            end=end,
            order=order,
            limit=limit,
            page_token=page_token,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "ListSendEvents200Response",
            '400': "ErrorSchema",
            '401': "ErrorSchema",
            '403': "ErrorSchema",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def list_send_events_sync(
        self,
        event_type: Annotated[Optional[List[StrictStr]], Field(description="Return only these event types. Repeat the parameter to include more than one.")] = None,
        bounce_class: Annotated[Optional[StrictStr], Field(description="Return only bounces of this class.")] = None,
        recipient: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for this recipient email address.")] = None,
        recipient_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only events for recipients at this domain.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        var_from: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for messages sent from this email address.")] = None,
        grant_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=36)]], Field(description="Return only events for messages sent by this Agent Account grant.")] = None,
        message_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=512)]], Field(description="Return only events for this message.")] = None,
        thread_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=64)]], Field(description="Return only events for messages in this Agent Account thread.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Return events at or after this time, as a Unix timestamp in seconds. Defaults to midnight UTC six days ago, so the default window covers the last 7 days. Activity is kept for 90 days, so an earlier value returns events from the last 90 days only.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Return events at or before this time, as a Unix timestamp in seconds. Defaults to the time of the request. Must not be earlier than `start`.")] = None,
        order: Annotated[Optional[StrictStr], Field(description="The sort order of the results by event time. `desc` returns the newest events first.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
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
    ) -> ListSendEvents200Response:
        """List send events (synchronous)

        Synchronous variant of :meth:`list_send_events`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.list_send_events(
                event_type=event_type,
                bounce_class=bounce_class,
                recipient=recipient,
                recipient_domain=recipient_domain,
                sending_domain=sending_domain,
                var_from=var_from,
                grant_id=grant_id,
                message_id=message_id,
                thread_id=thread_id,
                start=start,
                end=end,
                order=order,
                limit=limit,
                page_token=page_token,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def list_send_events_sync_with_http_info(
        self,
        event_type: Annotated[Optional[List[StrictStr]], Field(description="Return only these event types. Repeat the parameter to include more than one.")] = None,
        bounce_class: Annotated[Optional[StrictStr], Field(description="Return only bounces of this class.")] = None,
        recipient: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for this recipient email address.")] = None,
        recipient_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only events for recipients at this domain.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        var_from: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for messages sent from this email address.")] = None,
        grant_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=36)]], Field(description="Return only events for messages sent by this Agent Account grant.")] = None,
        message_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=512)]], Field(description="Return only events for this message.")] = None,
        thread_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=64)]], Field(description="Return only events for messages in this Agent Account thread.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Return events at or after this time, as a Unix timestamp in seconds. Defaults to midnight UTC six days ago, so the default window covers the last 7 days. Activity is kept for 90 days, so an earlier value returns events from the last 90 days only.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Return events at or before this time, as a Unix timestamp in seconds. Defaults to the time of the request. Must not be earlier than `start`.")] = None,
        order: Annotated[Optional[StrictStr], Field(description="The sort order of the results by event time. `desc` returns the newest events first.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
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
    ) -> ApiResponse[ListSendEvents200Response]:
        """List send events (synchronous)

        Synchronous variant of :meth:`list_send_events_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.list_send_events_with_http_info(
                event_type=event_type,
                bounce_class=bounce_class,
                recipient=recipient,
                recipient_domain=recipient_domain,
                sending_domain=sending_domain,
                var_from=var_from,
                grant_id=grant_id,
                message_id=message_id,
                thread_id=thread_id,
                start=start,
                end=end,
                order=order,
                limit=limit,
                page_token=page_token,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def list_send_events_sync_without_preload_content(
        self,
        event_type: Annotated[Optional[List[StrictStr]], Field(description="Return only these event types. Repeat the parameter to include more than one.")] = None,
        bounce_class: Annotated[Optional[StrictStr], Field(description="Return only bounces of this class.")] = None,
        recipient: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for this recipient email address.")] = None,
        recipient_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only events for recipients at this domain.")] = None,
        sending_domain: Annotated[Optional[Annotated[str, Field(strict=True, max_length=255)]], Field(description="Return only data for messages sent from this domain.")] = None,
        var_from: Annotated[Optional[Annotated[str, Field(strict=True, max_length=320)]], Field(description="Return only events for messages sent from this email address.")] = None,
        grant_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=36)]], Field(description="Return only events for messages sent by this Agent Account grant.")] = None,
        message_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=512)]], Field(description="Return only events for this message.")] = None,
        thread_id: Annotated[Optional[Annotated[str, Field(strict=True, max_length=64)]], Field(description="Return only events for messages in this Agent Account thread.")] = None,
        start: Annotated[Optional[StrictInt], Field(description="Return events at or after this time, as a Unix timestamp in seconds. Defaults to midnight UTC six days ago, so the default window covers the last 7 days. Activity is kept for 90 days, so an earlier value returns events from the last 90 days only.")] = None,
        end: Annotated[Optional[StrictInt], Field(description="Return events at or before this time, as a Unix timestamp in seconds. Defaults to the time of the request. Must not be earlier than `start`.")] = None,
        order: Annotated[Optional[StrictStr], Field(description="The sort order of the results by event time. `desc` returns the newest events first.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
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
        """List send events (synchronous)

        Synchronous variant of :meth:`list_send_events_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.list_send_events_without_preload_content(
                event_type=event_type,
                bounce_class=bounce_class,
                recipient=recipient,
                recipient_domain=recipient_domain,
                sending_domain=sending_domain,
                var_from=var_from,
                grant_id=grant_id,
                message_id=message_id,
                thread_id=thread_id,
                start=start,
                end=end,
                order=order,
                limit=limit,
                page_token=page_token,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _list_send_events_serialize(
        self,
        event_type,
        bounce_class,
        recipient,
        recipient_domain,
        sending_domain,
        var_from,
        grant_id,
        message_id,
        thread_id,
        start,
        end,
        order,
        limit,
        page_token,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
            'event_type': 'multi',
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
        # process the query parameters
        if event_type is not None:
            
            _query_params.append(('event_type', event_type))
            
        if bounce_class is not None:
            
            _query_params.append(('bounce_class', bounce_class))
            
        if recipient is not None:
            
            _query_params.append(('recipient', recipient))
            
        if recipient_domain is not None:
            
            _query_params.append(('recipient_domain', recipient_domain))
            
        if sending_domain is not None:
            
            _query_params.append(('sending_domain', sending_domain))
            
        if var_from is not None:
            
            _query_params.append(('from', var_from))
            
        if grant_id is not None:
            
            _query_params.append(('grant_id', grant_id))
            
        if message_id is not None:
            
            _query_params.append(('message_id', message_id))
            
        if thread_id is not None:
            
            _query_params.append(('thread_id', thread_id))
            
        if start is not None:
            
            _query_params.append(('start', start))
            
        if end is not None:
            
            _query_params.append(('end', end))
            
        if order is not None:
            
            _query_params.append(('order', order))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        if page_token is not None:
            
            _query_params.append(('page_token', page_token))
            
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
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/activity/send',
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


