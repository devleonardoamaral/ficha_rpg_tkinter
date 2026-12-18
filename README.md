# COMANDO COMPILAÇÃO

## Linux
```bash
pyinstaller \
    --onefile \
    --name "FichaGhanor_$(grep '^ID=' /etc/os-release | cut -d= -f2 | tr -d '"' | sed 's/./\U&/')_$(grep '^VERSION_ID=' /etc/os-release | cut -d= -f2)_$(arch)" \
    --paths src \
    --collect-data customtkinter \
    --optimize 2 \
    --clean \
    --noconfirm \
    src/ficha_ghanor/__main__.py
```

## Windows
```powershell
pyinstaller `
    --onefile `
    --name "FichaGhanor_Windows_$([System.Runtime.InteropServices.RuntimeInformation]::OSArchitecture.ToString().ToLower())" `
    --paths src `
    --collect-data customtkinter `
    --optimize 2 `
    --clean `
    --noconfirm `
    src/ficha_ghanor/__main__.py
```
