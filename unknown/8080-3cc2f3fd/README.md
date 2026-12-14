# СМ6337 / СМ6337.02 printer firmware (3cc2f3fd)

This 8 KiB 8080-compatible ROM builds a Russian **СМ6337 / СМ6337.02**
printer switch report. The physical variant and chip markings are unknown.
Calls to 2066h and 206Dh align with offsets 0066h and 006Dh, placing the
image at 2000h. See the [report reconstruction](../../analysis/20261212-8080/).

## Acquisition

On 2026-12-12 the owner described a 28-pin 27-series chip. Two T48 reads
with MiniPro's M27256@DIP28 profile agreed. The first 16 KiB were FF and
the upper 16 KiB held two identical copies of the image. Two 2764@DIP28
reads matched each copy byte for byte. This pattern suggests a 2764-class
part. Physical capacity remains unconfirmed.

MiniPro skipped ID checks (-x). An intermediate M2764@DIP28 lookup failed
before reading because the database lacked that name. MiniPro warned about
the older T48 firmware. All four completed reads returned success.
