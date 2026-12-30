# Улыўма физика курсы бойынша компьютерлик практикум

Computer practicum in general physics · DGU 72830

ABDIKAMALOV B. A., TAGAEV M. B., XOJANAZAROVA R. M., JUMABAYEVA G. K., KALILAEV A. S., KALMAGANBETOVA B. A.


This collection contains 105 Wolfram Mathematica notebooks across six physics subjects.
The notebook contents remain unchanged from the supplied workshop archive.
The catalogue corrects the mechanics link to `m14_Kepler.nb` and includes `molecular_physics/mp17.nb`.

## Open a notebook on any desktop system

1. Install and activate Wolfram Mathematica or the Wolfram desktop application with Mathematica access.
2. Download a `.nb` file from the practicum page.
3. Open Mathematica. Choose **File > Open** and select the downloaded file.

You can also double-click the file when your system associates `.nb` files with Mathematica.
The website provides notebook files. It does not install Mathematica or include a Mathematica license.

## Open directly from the catalogue on Windows

1. Download the complete practicum ZIP.
2. Extract the entire ZIP to a permanent folder. Do not open the catalogue inside the ZIP.
3. Keep `index.html`, the six subject folders, and the `wolfram` folder together.
4. Run `wolfram\install.cmd` once. Administrator rights are not required.
5. Open `index.html` in your browser, or return to the online practicum page.
6. In the opening instructions, select **I installed the Windows opener on this computer.**
7. Choose a subject, then choose **Open in Mathematica** beside a notebook.
8. Allow the browser to open the application when it asks.

The opening link uses the local copy from the extracted folder. It does not fetch a newer online copy.
If you move the folder or download a new practicum ZIP, run `wolfram\install.cmd` from the new folder.
To remove this link handler, run `wolfram\uninstall.cmd` before deleting or moving the folder.
Only one extracted workshop folder can supply the `wolframnb:` handler at a time.

The helper first checks the Windows `.nb` association. It then checks known Wolfram installation locations.
If Mathematica is not found, right-click a `.nb` file and select Mathematica through **Open with**.
You can always use **File > Open** in Mathematica instead.

## macOS and Linux

Use the `.nb` download link, then open the file in Mathematica.
The optional `wolfram` helper supports Windows only.

## What the Windows helper changes

The installer registers `wolframnb:` for your Windows account only.
The helper accepts only the exact notebook paths listed in `wolfram/notebooks.txt`.
It opens local notebook files. It does not download files or send commands to evaluate notebook cells.
The helper does not change your standard `.nb` file association.

## Wolfram documentation

- [Wolfram notebook files and file associations](https://www.wolfram.com/technologies/nb/)
- [Using the notebook interface](https://reference.wolfram.com/language/tutorial/UsingANotebookInterface.html)
- [Launching Wolfram](https://reference.wolfram.com/language/tutorial/LaunchingWolfram.html)

Russian instructions: [README_RU.md](README_RU.md).
