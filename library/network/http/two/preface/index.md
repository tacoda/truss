<!-- source: library/network/http/two/preface/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP/2 connection preface

At startup each HTTP/2 peer sends its initial settings. The client precedes its SETTINGS frame with connection magic. The session applies and acknowledges received settings. [Peer settings](../../../../../library/network/http/two/settings/index.md) · [Connection preface](https://www.rfc-editor.org/rfc/rfc9113.html#section-3.4)

## Contract guarantees

A ready preface read returns a bounded SETTINGS payload at the offset for the peer's role. Its length counts whole entries and its end identifies where framing resumes.

Writing the default preface produces the exact client magic when required and the exact empty SETTINGS frame for either role. It preserves bytes beyond the written extent and leaves an undersized destination unchanged. [Contract](../../../../../library/network/http/two/preface/http_two_preface.truss.md)
