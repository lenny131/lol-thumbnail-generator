import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Window {
    width: 600
    height: 800
    visible: true
    title: "League of Legends Thumbnail Generator"

    function getMatchResults(textToSet) {
        match_results.text = backend.get_match_results("api key", "match id", "GoldenDango", "49583")
    }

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
        ScrollView {
            width: 300
            height: 200

            Text {
                id: match_results
                text: ""
            }
        }
    }
}