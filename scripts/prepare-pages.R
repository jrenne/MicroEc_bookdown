# Keep GitHub Pages output static and preserve the previous chapter URLs.
prepare_pages <- function(output_dir = "docs") {
  if (!file.exists(file.path(output_dir, "index.html"))) return(invisible(NULL))
  invisible(file.create(file.path(output_dir, ".nojekyll")))
  redirects <- c(
    "models-of-count-data.html" = "count-data.html",
    "tobit-and-sample-selection-models.html" = "tobit-selection.html"
  )
  for (old in names(redirects)) {
    target <- unname(redirects[[old]])
    if (!file.exists(file.path(output_dir, target))) stop("Missing redirect target: ", target)
    writeLines(c(
      '<!doctype html><html lang="en"><head><meta charset="utf-8">',
      '<meta name="viewport" content="width=device-width,initial-scale=1">',
      sprintf('<link rel="canonical" href="%s">', target),
      sprintf('<meta http-equiv="refresh" content="0; url=%s">', target),
      '<title>Micro-Econometrics — chapter moved</title>',
      sprintf('<script>location.replace("%s" + location.search + location.hash);</script>', target),
      sprintf('</head><body><p><a href="%s">Continue to the updated chapter</a>.</p></body></html>', target)
    ), file.path(output_dir, old))
  }
  invisible(NULL)
}
if (sys.nframe() == 0L) prepare_pages()
