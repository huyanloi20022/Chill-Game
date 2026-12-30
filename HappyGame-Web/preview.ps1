$path=(Get-Location).Path
$url=([uri](Join-Path $path 'index.html')).AbsoluteUri
Start-Process -FilePath 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe' -WindowStyle Hidden -ArgumentList "--headless=new --no-first-run --disable-background-networking --user-data-dir=`"$path\test-profile`" --enable-unsafe-swiftshader --use-angle=swiftshader --window-size=1280,720 --screenshot=`"$path\preview.png`" --virtual-time-budget=300 $url" -Wait

