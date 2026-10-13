# Opens each built report in Word, fills in the table of contents and the lists of tables and
# figures (they are Word fields, so only Word can compute their page numbers), saves the file,
# and writes a PDF beside it. Run from Windows PowerShell after build_report.py:
#
#     powershell -ExecutionPolicy Bypass -File presentation\final_report\finish_in_word.ps1

$folder = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$files = Get-ChildItem -Path $folder -Filter "Final_Report_*.docx" | Where-Object { $_.Name -notlike "~*" }

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    foreach ($file in $files) {
        $doc = $word.Documents.Open($file.FullName)
        foreach ($toc in $doc.TablesOfContents) { $toc.Update() }
        # A chapter heading is "CHAPTER n", a line break, then the title. Keep it on one line in the contents.
        $find = $doc.TablesOfContents.Item(1).Range.Find
        $null = $find.Execute("^l", $false, $false, $false, $false, $false, $true, 0, $false, " ", 2)
        $pages = $doc.ComputeStatistics(2)
        $doc.Save()
        $pdf = [System.IO.Path]::ChangeExtension($file.FullName, ".pdf")
        $doc.ExportAsFixedFormat($pdf, 17)
        $doc.Close($false)
        Write-Output ("{0}: {1} pages" -f $file.Name, $pages)
    }
}
finally {
    $word.Quit()
}
