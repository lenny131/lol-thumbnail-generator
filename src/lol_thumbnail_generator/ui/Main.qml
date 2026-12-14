import QtQuick
import QtQuick.Controls.Basic
import QtQuick.Layouts

Window {
    width: 800
    height: 800
    visible: true
    title: "League of Legends Thumbnail Generator"

    function getMatchResults() {
        match_results.text = backend.get_match_results("api key", "match id", "GoldenDango", "49583")
        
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
            
            Button {
                text: "Generate image..."
                palette.buttonText: "black"
                onClicked:  generateImage()
            }
        }
    }
}