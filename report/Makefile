default: clean
	pdflatex --shell-escape report.tex
	bibtex                  report.aux
	pdflatex --shell-escape report.tex
	pdflatex --shell-escape report.tex

clean:
	rm -rf _minted-report
	rm -f *.{aux,bbl,blg,log,out,vtc,log,cut}
