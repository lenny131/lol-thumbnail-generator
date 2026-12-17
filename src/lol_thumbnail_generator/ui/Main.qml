import QtCore
import QtQuick
import QtQuick.Controls.Basic
import QtQuick.Layouts
import QtQuick.Dialogs

Window {
    width: 800
    height: 800
    visible: true
    title: "League of Legends Thumbnail Generator"

    function getMatchResults() {
        match_results.text = backend.get_match_results(api_key.text, match_id.text, player_name.text, player_tagline.text)
        
        skinModel.clear()
        let skins = backend.get_skins()
        for (let i = 0; i < skins.length; i++) {
            skinModel.append(skins[i])
        }
        if (skinModel.count > 0) {
            skinDropdown.currentIndex = 0
        }
    }

    function generateImage() {
        backend.generate_image()
    }

    ScrollView {
        anchors.fill: parent

        ColumnLayout {
            //anchors.fill:  parent
            Text {
                text: backend.get_license_notice()
            }
            Text {
                text: "Enter input values:"
            }
            RowLayout{
                Text {
                    text: "API Key: "
                }
                TextField {
                    id: api_key
                }
            }
            RowLayout{
                Text {
                    text: "Match Id: "
                }
                TextField {
                    id: match_id
                }
            }
            RowLayout{
                Text {
                    text: "Player Name: "
                }
                TextField {
                    id: player_name
                }
            }
            RowLayout{
                Text {
                    text: "Player Tagline: "
                }
                TextField {
                    id: player_tagline
                }
            }
            Button {
                text: "Get match results..."
                palette.buttonText: "black"
                //Layout.alignment: Qt.AlignHCenter
                onClicked:  getMatchResults()
            }
            

            Text {
                id: match_results
                text: ""
            }

            ListModel {
                id: skinModel
            }

            RowLayout {
                Text {
                    text: "Selected Skin: "
                }
                
                ComboBox {
                    id: skinDropdown
                    model: skinModel
                    textRole: "text"
                    valueRole: "id"

                    contentItem: Text {
                        leftPadding: 10
                        rightPadding: skinDropdown.indicator.width + skinDropdown.spacing
                        text: skinDropdown.displayText
                        font: skinDropdown.font
                        color: "#f0e6d2"
                        verticalAlignment: Text.AlignVCenter
                        elide: Text.ElideRight
                    }

                    onActivated: (index) => {
                        // currentValue automatically extracts the property defined in valueRole
                        backend.select_skin(currentValue)
                    }
                }
            }
            RowLayout {
                Button {
                    text: "Preview image..."
                    palette.buttonText: "black"
                    onClicked:  generateImage()
                }
                Button {
                    text: "Save image..."
                    palette.buttonText: "black"
                    onClicked:  saveFileDialog.open()
                }
            }
            FileDialog {
                id: saveFileDialog
                title: "Save File"
                fileMode: FileDialog.SaveFile
                currentFolder: StandardPaths.standardLocations(StandardPaths.PicturesLocation)[0]
                defaultSuffix: "png"
                nameFilters: ["PNG images (*.png)", "All files (*)"]

                onAccepted: {
                    // selectedFile returns a QUrl (e.g., "file:///C:/Users/Name/Pictures/output.png")
                    console.log("Saving to:", selectedFile)
                    backend.generate_image(selectedFile)
                }
            }
        }
    }
}