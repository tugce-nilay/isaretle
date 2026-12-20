# Bağımsız test verisi: zip içindeki harf klasörlerinden her harf için
# en fazla $PerClass görüntüyü çıkarır. __MACOSX çöp klasörü atlanır.
# Dosya adlarının başına üst klasör adı (Train_, Test_ gibi) eklenir.
param(
    [Parameter(Mandatory = $true)][string]$Zip,
    [string]$Dest = "data\asl2_raw",
    [int]$PerClass = 300
)

if (-not [IO.Path]::IsPathRooted($Zip))  { $Zip  = Join-Path (Get-Location).Path $Zip }
if (-not [IO.Path]::IsPathRooted($Dest)) { $Dest = Join-Path (Get-Location).Path $Dest }

$letters = "ABCDEFGHIKLMNOPQRSTUVWXY".ToCharArray() | ForEach-Object { [string]$_ }
$exts = ".jpg", ".jpeg", ".png"

Add-Type -AssemblyName System.IO.Compression.FileSystem
$z = [IO.Compression.ZipFile]::OpenRead($Zip)
$entries = $z.Entries | Where-Object {
    $_.Name -ne "" -and $_.FullName -notlike "__MACOSX/*" -and
    $exts -contains ([IO.Path]::GetExtension($_.Name).ToLower())
}
$groups = $entries | Where-Object { $_.FullName.Split('/').Count -ge 3 } |
          Group-Object { $_.FullName.Split('/')[1] }

$ok = 0; $fail = 0; $firstError = $null
foreach ($g in $groups) {
    if ($letters -notcontains $g.Name) { continue }
    $dir = Join-Path $Dest $g.Name
    New-Item -ItemType Directory -Force $dir | Out-Null
    $pick = $g.Group | Get-Random -Count ([Math]::Min($PerClass, $g.Count)) -SetSeed 42
    foreach ($e in $pick) {
        $top = $e.FullName.Split('/')[0]
        try {
            [IO.Compression.ZipFileExtensions]::ExtractToFile($e, (Join-Path $dir ($top + "_" + $e.Name)), $true)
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
