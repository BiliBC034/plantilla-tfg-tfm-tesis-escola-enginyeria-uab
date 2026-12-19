# Compilación de la presentación (Beamer, pdflatex) con latexmk.
# LaTeX Workshop (VS Code) ejecuta «latexmk presentation.tex» al guardar y
# refresca el visor; ver ../.vscode/settings.json.

$pdf_mode = 1;                     # generar PDF con pdflatex
$out_dir  = '.output';            # salida en .output (coincide con settings.json)
$aux_dir  = '.output';

# pdflatex -output-directory NO crea la carpeta: la creamos nosotros.
use File::Path qw(make_path);
make_path($out_dir) unless -d $out_dir;

# --- Arreglo del código de salida espurio -----------------------------------
# Esta instalación de pdflatex (TeX Live sobre WSL2) devuelve código de salida 1
# AUNQUE la compilación termine con éxito (escribe el PDF y el .log no tiene
# ningún error «! ...»). latexmk lo tomaría por fallo (exit 12) y VS Code no
# refrescaría el visor ni el PDF. Envolvemos pdflatex: si el .log no contiene un
# error real de LaTeX, forzamos el código 0; si lo contiene, propagamos el fallo.
$pdflatex = 'internal robustpdflatex %O %S';
sub robustpdflatex {
    my @args = @_;
    my $rc = system('pdflatex',
                    '-synctex=1', '-interaction=nonstopmode', '-file-line-error',
                    @args);
    return 0 if $rc == 0;
    # Localizar el .log a partir de -output-directory y el .tex de los argumentos.
    my ($odir, $tex) = ('.', '');
    for my $a (@args) {
        $odir = $1 if $a =~ /^-output-directory=(.*)$/;
        $tex  = $a  if $a =~ /\.tex$/;
    }
    (my $base = $tex) =~ s/\.tex$//;  $base =~ s{.*/}{};
    my $log = ($odir eq '.' ? "$base.log" : "$odir/$base.log");
    if (open my $fh, '<', $log) {
        local $/; my $c = <$fh>; close $fh;
        return $rc if $c =~ /^! |Emergency stop|no output PDF file produced/m;
    }
    return 0;   # sin error real: código 1 espurio de WSL, tratar como éxito
}
