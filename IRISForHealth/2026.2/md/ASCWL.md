---
id: ASCWL
title: Secure Custom Web Application Logins
product: IRISForHealth
version: 2026.2
release: Version 2026.2
doc_date: 2026-09-09
pages: 6
source_pdf: PDF/pdfs.zip!pdfs/pdfs/ASCWL.pdf
source_url: "https://docs.intersystems.com/irisforhealth20262/csp/docbook/DocBook.UI.Page.cls?KEY=ASCWL"
generated_by: pdf2md.py 1.0.0
---

# Secure Custom Web Application Logins

## Contents

- [1 About Creating a Custom Zen Login Page](#ASCWL_zen)
- [2 See Also](#ASCWL_seealso)

In addition to REST applications, InterSystems products support CSP applications and Zen applications; Zen applications are legacy only. When creating custom login pages for CSP and Zen applications, it is important that you follow recommended protocols. These protocols provide greater security and minimize incompatibilities on upgrades to new products or versions.

<a id="ASCWL_zen"></a>

## 1 About Creating a Custom Zen Login Page

When creating a custom Zen login page, use the <loginForm> component as described in [Controlling Access to Applications](https://docs.intersystems.com/latest/csp/docbook/Doc.View.cls?KEY=GZAP_security#GZAP_security_application_login) in [*Developing Zen Applications*](https://docs.intersystems.com/latest/csp/docbook/Doc.View.cls?KEY=GZAP).

> [!IMPORTANT]
> When creating a custom login page, you must use the <loginForm> component. Other approaches for creating login pages in Zen applications can cause problems of various kinds.

If you have written custom login pages that do not use the <loginForm> component and you apply any changes from InterSystems that upgrade or secure your instance, your login pages may fail without error messages. For example, users may attempt to log in with valid usernames and passwords, but their logins will fail without any visible cause. This situation may indicate that you need to change your custom login to use the required approach.

<a id="ASCWL_seealso"></a>

## 2 See Also

- [Introduction to CSP-based Web Applications](GCSP.md#GCSP_intro)
