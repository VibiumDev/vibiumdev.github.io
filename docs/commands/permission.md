---
title: vibium permission
sidebar:
  badge: Nightly
---

Grant, deny or reset a browser permission for an origin.

## Synopsis

> **Nightly only.** This command is in the nightly builds but not yet in the latest npm release. See [What's in Nightly](../nightly.md).

```
vibium permission [name] [granted|denied|prompt] [flags]
```

## Flags

```
    --origin string   Origin the permission applies to (default: the current page's origin)
```

## Examples

```sh
vibium permission geolocation granted
# → Permission geolocation set to granted for https://example.com

vibium permission notifications denied --origin https://example.com
# Answer for an origin other than the current page's

vibium permission camera prompt
# Back to asking
```
