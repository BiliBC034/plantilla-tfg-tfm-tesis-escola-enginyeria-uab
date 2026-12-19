# Modo PDF con pdflatex y opciones de compilación, para que `latexmk` (sin flags)
# funcione igual desde la terminal y desde la receta "latexmk (latexmkrc)" de
# VS Code. %O lleva las opciones que añade latexmk (-recorder, -output-directory).
$pdf_mode = 1;
$pdflatex = 'pdflatex -synctex=1 -interaction=nonstopmode -file-line-error %O %S';

# Enviar todo lo generado (.aux, .log, .toc, .lof, .lot, .pdf, .bbl, ...)
# a la carpeta .output en lugar de la raíz del proyecto.
$out_dir = '.output';
$aux_dir = '.output';

# pdfTeX's -output-directory does NOT create nested folders, so any subdirectory
# that holds \include'd files (abstract, Chapter1, Chapter2, ...) must already
# exist under .output. Mirror the source subdirectories before each compilation.
use File::Path qw(make_path);
for my $dir (glob('*/'), glob('*/*/')) {
    make_path("$out_dir/$dir");
}
