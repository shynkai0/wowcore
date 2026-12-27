# WOW-001 — IRAS 19224-2707: original plate and morphology validation (F3.5)

**Branch:** `research/bootstrap-foundation`  
**Status:** research target defined; original MAMA image not yet retrieved or inspected.

## 1. Why this phase is required

F3.4 found a crowded optical/IR field and a catalogue-identity ambiguity:

- Gaia DR3 6765778040549357696 is matched to Pan-STARRS DR2 object 75562913955590531 within 0.037″.
- It lies 0.549″ from USNO-B1.0 0629-1065399 / NOMAD 0629-1139799.
- The 2011 paper instead cites USNO-B1.0 0629-1065389 / NOMAD 0629-1139789, a separate nearby object with a large, Gaia-unconfirmed proper-motion solution.
- The IRAS PSC centroid is 5.15″ from the leading Gaia source and has a 95% error ellipse of 27″ × 18″.
- Gontcharov's claimed ~10″ nebula was identified visually in a 59.27″ × 51.09″ ESO-MAMA image, Figure 8.6. The image is needed to determine which catalogue source, if any, is embedded in the feature.

A catalogue-only nearest-neighbour match cannot settle this.

## 2. Original source and image service

Gontcharov (2011), Figure 8.6, identifies the source image as `MAMA.R.ESO` from the Digital Sky Survey ESO-MAMA material. The paper states that the candidate is marked by a large arrow and the cutout spans 59.27″ × 51.09″.

A matching archival service has been located:

- **Service:** ESO survey digitized by MAMA (POSSE)
- **Publisher:** Paris Astronomical Data Centre
- **IVOA identifier:** `ivo://padc.obspm.astro/esor/q/i`
- **SIA endpoint:** `http://voparis-tap-astro.obspm.fr/esor/q/i/siap.xml?`
- **Service record:** https://vao.stsci.edu/directory/getRecord.aspx?id=ivo://padc.obspm.astro/esor/q/i
- **Interactive page:** http://voparis-tap-astro.obspm.fr/esor/q/i/form

The service record identifies it as an active Simple Image Access service providing ESO survey scans digitized by MAMA. A live request was attempted from the research environment but failed at the outbound proxy/tunnel layer. This is an access failure, not evidence that the plate is absent.

Fallback image sources, to be treated as separate data products rather than substitutes for the original MAMA plate:

- STScI DSS cutout API: https://archive.stsci.edu/cgi-bin/dss_search
- ESO DSS archive: https://archive.eso.org/dss/dss
- Pan-STARRS DR2 image cutouts: https://ps1images.stsci.edu/

## 3. Required retrieval geometry

Retrieve a cutout large enough to contain the entire original 59.27″ × 51.09″ frame plus surrounding astrometric references. Prefer at least 2′ × 2′ for the first pass, then a higher-resolution central cutout.

The overlay must preserve distinct markers for:

1. Published Gontcharov coordinate: 19:25:35, −27:01:58.
2. IRAS PSC centroid: 291.394073°, −27.032682°.
3. Gaia DR3 6765778040549357696 / PS1 75562913955590531.
4. Gaia DR3 6765778040549360128.
5. USNO-B1.0 0629-1065399 / NOMAD 0629-1139799.
6. USNO-B1.0 0629-1065389 / NOMAD 0629-1139789.
7. AllWISE J192534.81-270157.6.

Do not conflate the two adjacent USNO sources.

## 4. Image analysis protocol

1. Preserve the original downloaded FITS and all headers; record SHA-256.
2. Read the WCS and verify coordinate system, equinox, pixel scale, orientation and plate epoch.
3. Inspect the original plate image without contrast manipulation; then generate a separately documented contrast-stretched working copy.
4. Fit the local background and estimate point-spread function from nearby unsaturated stars.
5. Test whether the alleged ~10″ feature is:
   - resolved/extended emission;
   - a blend of multiple point sources;
   - plate defects, scratches, emulsion artefacts or scan artefacts;
   - a background galaxy or unrelated nebular structure.
6. Compare morphology against Gaia/PS1 point-source positions and the AllWISE centroid, allowing for the different survey epochs and astrometric uncertainties.
7. Repeat the inspection in independent DSS/PS1 images. A feature seen on only one photographic plate is not sufficient evidence of a nebula.
8. If an extended object is confirmed, measure its centroid, angular size, position angle, surface-brightness profile and uncertainty.

## 5. Decision criteria

- **Nebula confirmed:** extended morphology is resolved in the original plate and independently supported by another survey or wavelength.
- **Blend confirmed:** the apparent feature is explained by multiple point sources, with no independent extended component.
- **Plate artefact likely:** the feature is not reproduced in independent data and has morphology consistent with a scan/plate defect.
- **Unresolved:** original plate cannot be retrieved or its quality is inadequate. Do not preserve the 10″ nebula as a physical fact.

## 6. Scientific questions to close

- Which of the two USNO objects is actually marked by the arrow in Figure 8.6?
- Is the Gaia/PS1 source 6765778040549357696 the optical counterpart nearest the published coordinate?
- Does the high-motion USNO-B1.0 0629-1065389 source correspond to a different nearby star?
- Is the 10″ feature spatially associated with either source or the IRAS centroid?
- Does the morphology support a supernova remnant, or is the old classification unsupported?

## 7. References

- Gontcharov (2011), Figure 8.6, section 8.7, pp. 152–153: https://fireras.su/126/docs/stpetersburg.pdf
- POSSE / ESO-MAMA service record: https://vao.stsci.edu/directory/getRecord.aspx?id=ivo://padc.obspm.astro/esor/q/i
- MAST DSS data access documentation: https://outerspace.stsci.edu/pages/viewpage.action?navigatingVersions=true&pageId=450200309
- Pan-STARRS DR2 image access: https://ps1images.stsci.edu/

**Phase verdict:** F3.5 is ready for data retrieval. The original MAMA image remains the critical missing evidence; no claim that the reported nebula is real is made until image-level validation is complete.
