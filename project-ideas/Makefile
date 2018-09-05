default: clean
	pdflatex project-ideas.tex
	bibtex   project-ideas.aux
	pdflatex project-ideas.tex
	pdflatex project-ideas.tex

clean:
	rm -f *.{aux,bbl,blg,log,out,vtc,log,cut}
