# Build the insurance pages
From this directory, run `python build-site.py && python expand.py` (Python 3). No dependencies. `expand.py` builds 18 top-level pages, updates the sitemap, and checks all their local assets, links and anchors. Existing standalone service pages are not regenerated. `python expand.py --preview` instead copies the expanded build to the local dist directory with review signage and no indexing.
 
The short intake prepares a draft email for the customer to send. It does not submit data to CRM or to an insurer. Existing application and service links are separate; test them with the relevant account owner before release.
