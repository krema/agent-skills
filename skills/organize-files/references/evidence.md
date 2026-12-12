# Evidence and limits

Reviewed 2026-12-12. A local file review exposed ambiguous drawing revisions and failed trash operations. These observations informed detail checks and destination verification. They provide no estimate of sorting accuracy.

[OpenCV 5.0](https://docs.opencv.org/5.0/extra_modules/img_hash.html) documents candidate retrieval. [ImageMagick](https://legacy.imagemagick.org/script/compare.php/) explains unequal image sizes. Neither defines a universal removal threshold. [Python shutil](https://docs.python.org/3/library/shutil.html#shutil.move) describes potential overwrites and copy fallback, motivating exclusive destination checks. These sources informed decisions only.

Format checks, journaling and recovery are engineering recommendations. Local readers and restore capabilities vary. Inventory tests cannot establish semantic accuracy or end-to-end recovery.
