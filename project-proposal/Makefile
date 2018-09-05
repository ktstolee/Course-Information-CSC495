default: clean
	pdflatex project-proposal.tex
	bibtex   project-proposal.aux
	pdflatex project-proposal.tex
	pdflatex project-proposal.tex

clean:
	rm -f *.{aux,bbl,blg,log,out,vtc,log,cut}
