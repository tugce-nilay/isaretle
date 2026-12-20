# Eğitim verisi: Root.zip içindeki Type_01_(Raw_Gesture) klasöründen
# her harf için en fazla $PerClass ham görüntüyü çıkarır (J ve Z hariç).
param(
    [Parameter(Mandatory = $true)][string]$Zip,
    [string]$Dest = "data\asl_raw_big",
    [int]$PerClass = 1500
)

if (-not [IO.Path]::IsPathRooted($Zip))  { $Zip  = Join-Path (Get-Location).Path $Zip }
if (-not [IO.Path]::IsPathRooted($Dest)) { $Dest = Join-Path (Get-Location).Path $Dest }

$letters = "ABCDEFGHIKLMNOPQRSTUVWXY".ToCharArray() | ForEach-Object { [string]$_ }

Add-Type -AssemblyName System.IO.Compression.FileSystem
$z = [IO.Compression.ZipFile]::OpenRead($Zip)
$entries = $z.Entries | Where-Object { $_.FullName -like "*/Type_01_(Raw_Gesture)/*" -and $_.Name -ne "" }
$groups = $entries | Group-Object { $_.FullName.Split('/')[2] }

$ok = 0; $fail = 0; $firstError = $null
foreach ($g in $groups) {
    if ($letters -notcontains $g.Name) { continue }
    $dir = Join-Path $Dest $g.Name
    New-Item -ItemType Directory -Force $dir | Out-Null
    $pick = $g.Group | Get-Random -Count ([Math]::Min($PerClass, $g.Count)) -SetSeed 42
    foreach ($e in $pick) {
        try {
            [IO.Compression.ZipFileExtensions]::ExtractToFile($e, (Join-Path $dir $e.Name), $true)
            $ok++
        } catch {
            $fail++
            if (-not $firstError) { $firstError = $_.Exception.Message }
        }
    }
    Write-Host "$($g.Name): $($pick.Count) çıkarıldı"
}
$z.Dispose()
Write-Host "Başarılı: $ok, Başarısız: $fail"
if ($firstError) { Write-Host "İlk hata: $firstError" }
