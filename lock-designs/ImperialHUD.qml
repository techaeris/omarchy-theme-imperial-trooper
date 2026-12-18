// Imperial Trooper — Weathered Plastoid — Asymmetric TK-421 Armor Spec HUD Lockscreen Design
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Anchored bottom-left to mirror the offset editorial column of Imperial Trooper
// Weathered Plastoid technical plates, mimicking a TK-421 armor specification readout
// with a restrained Tactical Crimson (#b8292f) status pip accent.
// Edit here or with:
//   omarchy-shell lock editDesign my-imperialhud
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 2

  readonly property int marginX: Math.round(Math.max(48, width * 0.052))
  readonly property int marginY: Math.round(Math.max(44, height * 0.062))
  readonly property int panelWidth: Math.min(448, Math.round(width * 0.32))

  // Imperial Trooper — Weathered Plastoid Light-Mode Palette
  readonly property color plastoidWhite: "#e9e8e4"
  readonly property color weatheredAsh: "#dcdad4"
  readonly property color armorSeam: "#c8c6c0"
  readonly property color scuffedDurasteel: "#cfcdc6"
  readonly property color hudPanel: Qt.rgba(233 / 255, 232 / 255, 228 / 255, 0.93)
  readonly property color ashStrip: Qt.rgba(220 / 255, 218 / 255, 212 / 255, 0.95)
  readonly property color softShadow: Qt.rgba(20 / 255, 21 / 255, 23 / 255, 0.22)
  readonly property color visorBlack: "#141517"
  readonly property color deepObsidian: "#0a0a0b"
  readonly property color borderCarbon: "#1c1d20"
  readonly property color matteCarbon: "#3f4247"
  readonly property color gunmetalGrey: "#52565c"
  readonly property color steelGrey: "#6c7075"
  readonly property color tacticalCrimson: "#b8292f"
  readonly property color brightCrimson: "#d6363c"
  readonly property color fieldOlive: "#3a6b4c"
  readonly property color imperialSlate: "#2e5077"

  readonly property string monoFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["JetBrainsMono Nerd Font", "Adwaita Mono", "Liberation Mono", "DejaVu Sans Mono"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "monospace"
  }

  property bool useImperial: true

  function parseWeatherUnit(jsonText) {
    try {
      var cfg = JSON.parse(jsonText)
      if (cfg && Array.isArray(cfg.plugins)) {
        for (var i = 0; i < cfg.plugins.length; i++) {
          var p = cfg.plugins[i]
          if (p && p.id === "io.github.sirjul1337.lock-explorer" && typeof p.weatherUnit === "string") {
            var pu = p.weatherUnit.toLowerCase()
            if (pu === "metric" || pu === "c") return false
            if (pu === "imperial" || pu === "f") return true
          }
        }
      }
      var layout = cfg && cfg.bar && cfg.bar.layout
      if (layout && typeof layout === "object") {
        var zones = Object.keys(layout)
        for (var z = 0; z < zones.length; z++) {
          var list = layout[zones[z]]
          if (!Array.isArray(list)) continue
          for (var j = 0; j < list.length; j++) {
            var entry = list[j]
            if (entry && entry.id === "omarchy.weather" && typeof entry.unit === "string") {
              var u = entry.unit.toLowerCase()
              if (u === "metric") return false
              if (u === "imperial") return true
            }
          }
        }
      }
    } catch (e) {}
    return true
  }

  CappedFile {
    path: Quickshell.env("HOME") + "/.config/omarchy/shell.json"
    maxBytes: 65536
    onLoaded: lock.useImperial = lock.parseWeatherUnit(text())
  }

  LiveWeather {
    id: weather
    lock: lock
  }

  readonly property string weatherTemp: weather.current
    ? (lock.useImperial ? weather.current.temp_F + "°F" : weather.current.temp_C + "°C")
    : ""
  readonly property string weatherDisplay: weatherTemp.length > 0
    ? (weather.condition.length > 0 ? weatherTemp + "  •  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Crisp light-mode wallpaper presentation (minimal dim so technical plates remain vivid)
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.02
    dim: 0.02
    contrast: 0.02
    vignette: true
    vignetteTop: 0.08
    vignetteMiddle: 0.0
    vignetteBottom: 0.12
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Top-Left TK-421 Tactical Header Badge
  Rectangle {
    anchors.left: parent.left
    anchors.top: parent.top
    anchors.leftMargin: lock.marginX
    anchors.topMargin: Math.round(lock.marginY * 0.78)
    opacity: lock.snapshotMode ? 0 : 1
    width: topBadgeRow.implicitWidth + 28
    height: 32
    radius: 2
    color: lock.hudPanel
    border.width: 1
    border.color: lock.borderCarbon

    Rectangle {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      width: 4
      color: lock.activeInput ? lock.tacticalCrimson : lock.visorBlack
    }

    Row {
      id: topBadgeRow
      anchors.centerIn: parent
      anchors.horizontalCenterOffset: 2
      spacing: 10

      Rectangle {
        width: 7
        height: 7
        anchors.verticalCenter: parent.verticalCenter
        color: lock.tacticalCrimson
      }

      Text {
        text: lock.fingerprintConfigured ? "󰆠" : "󰌾"
        textFormat: Text.PlainText
        color: lock.visorBlack
        font.family: Style.font.family
        font.pixelSize: Style.font.subtitle
        anchors.verticalCenter: parent.verticalCenter
      }

      Text {
        text: lock.fingerprintConfigured
          ? lock.fingerprintHint(lock.tr("BIOMETRIC READY")).toUpperCase()
          : "TK-421  //  MK-IV PLASTOID  //  STANDBY"
        textFormat: Text.PlainText
        color: lock.visorBlack
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.88)
        font.weight: Font.Bold
        font.letterSpacing: 2.2
        anchors.verticalCenter: parent.verticalCenter
      }
    }
  }

  // 3. Asymmetric Bottom-Left TK-421 Armor Specification HUD & Auth Column
  Rectangle {
    id: hudBlock
    anchors.left: parent.left
    anchors.bottom: parent.bottom
    anchors.leftMargin: lock.marginX
    anchors.bottomMargin: lock.marginY
    width: lock.panelWidth
    height: blockCol.implicitHeight + 52
    radius: 2
    color: lock.hudPanel
    border.width: 2
    border.color: lock.borderCarbon

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.6
      shadowVerticalOffset: 8
    }

    // Left vertical Visor Black / Tactical Crimson armor seam spine
    Rectangle {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      anchors.margins: 5
      width: 4
      color: lock.activeInput ? lock.tacticalCrimson : lock.visorBlack
    }

    // Inner Gunmetal Grey hairline frame
    Rectangle {
      anchors.fill: parent
      anchors.margins: 5
      color: "transparent"
      border.width: 1
      border.color: lock.withAlpha(lock.gunmetalGrey, 0.48)
    }

    // Top-right & bottom-right tactical corner pips
    Rectangle { x: parent.width - 14; y: 10; width: 5; height: 5; color: lock.tacticalCrimson }
    Rectangle { x: parent.width - 14; y: parent.height - 15; width: 5; height: 5; color: lock.visorBlack }

    Column {
      id: blockCol
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.verticalCenter: parent.verticalCenter
      anchors.leftMargin: 28
      anchors.rightMargin: 24
      spacing: 12

      // Armor specification header row
      Row {
        visible: !lock.hideTime
        width: parent.width
        spacing: 10

        Rectangle {
          width: 6
          height: 6
          anchors.verticalCenter: parent.verticalCenter
          color: lock.tacticalCrimson
        }

        Text {
          text: "UNIT TK-421 // ARMOR SPEC"
          textFormat: Text.PlainText
          color: lock.matteCarbon
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.84)
          font.weight: Font.Bold
          font.letterSpacing: 2.6
        }

        Item { width: 6; height: 1 }

        Text {
          text: "MK-IV"
          textFormat: Text.PlainText
          color: lock.tacticalCrimson
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.84)
          font.weight: Font.Bold
          font.letterSpacing: 2.2
        }
      }

      // Large Visor-Black Stencil Clock (HH:mm)
      Text {
        visible: !lock.hideTime
        width: parent.width
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.deepObsidian
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 5.6)
        font.weight: Font.ExtraBold
        font.letterSpacing: 5
        minimumPixelSize: 28
        fontSizeMode: Text.HorizontalFit
        lineHeight: 0.94
      }

      // TK-421 Tactical Armor Specification Telemetry Strip (stencil bars + crimson pip)
      Rectangle {
        visible: !lock.hideTime
        width: parent.width
        height: 26
        color: lock.ashStrip
        border.width: 1
        border.color: lock.withAlpha(lock.gunmetalGrey, 0.55)

        Row {
          anchors.left: parent.left
          anchors.leftMargin: 10
          anchors.verticalCenter: parent.verticalCenter
          spacing: 5

          Rectangle { width: 5; height: 14; color: lock.visorBlack }
          Rectangle { width: 3; height: 14; color: lock.matteCarbon }
          Rectangle { width: 2; height: 14; color: lock.gunmetalGrey }
          Rectangle { width: 4; height: 10; anchors.verticalCenter: parent.verticalCenter; color: lock.tacticalCrimson }

          Item { width: 4; height: 1 }

          Text {
            text: "COMPOSITE #E9E8E4"
            textFormat: Text.PlainText
            color: lock.matteCarbon
            font.family: lock.monoFont
            font.pixelSize: Math.round(Style.font.baseSize * 0.72)
            font.weight: Font.Bold
            font.letterSpacing: 1.6
            anchors.verticalCenter: parent.verticalCenter
          }
        }

        // Right-aligned status pips (Visor Black, Field Olive, Tactical Crimson)
        Row {
          anchors.right: parent.right
          anchors.rightMargin: 10
          anchors.verticalCenter: parent.verticalCenter
          spacing: 6

          Text {
            text: "OPTICS OK"
            textFormat: Text.PlainText
            color: lock.gunmetalGrey
            font.family: lock.monoFont
            font.pixelSize: Math.round(Style.font.baseSize * 0.70)
            font.weight: Font.Bold
            font.letterSpacing: 1.6
            anchors.verticalCenter: parent.verticalCenter
          }

          Rectangle { width: 5; height: 5; anchors.verticalCenter: parent.verticalCenter; color: lock.visorBlack }
          Rectangle { width: 5; height: 5; anchors.verticalCenter: parent.verticalCenter; color: lock.fieldOlive }
          Rectangle { width: 5; height: 5; anchors.verticalCenter: parent.verticalCenter; color: lock.tacticalCrimson }
        }
      }

      // Date + live weather column
      Column {
        visible: !lock.hideTime
        spacing: 3

        Text {
          text: (lock.date("dddd") + "  //  " + lock.date("d MMM yyyy")).toUpperCase()
          textFormat: Text.PlainText
          color: lock.visorBlack
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.96)
          font.weight: Font.DemiBold
          font.letterSpacing: 2.0
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.gunmetalGrey
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.weight: Font.DemiBold
          font.letterSpacing: 1.8
        }
      }

      // Weathered Ash password field
      PasswordField {
        id: field
        lock: lock
        width: parent.width
        height: 46
        radius: 2
        outlineThickness: 2
        showLockGlyph: true
        shakeOnFail: true
        textAlignment: TextInput.AlignLeft
        placeholder: lock.tr("CLEARANCE CODE")
        color: lock.ashStrip
        textColor: lock.deepObsidian
        mutedColor: lock.gunmetalGrey
        accentColor: lock.tacticalCrimson
        errorColor: lock.tacticalCrimson
        outlineColor: lock.activeInput ? lock.tacticalCrimson : lock.borderCarbon
        outlineErrorColor: lock.brightCrimson
      }

      Binding {
        target: field.input
        property: "color"
        value: field.revealed ? lock.deepObsidian : lock.visorBlack
      }

      // Footer status row
      Row {
        width: parent.width
        spacing: 8
        opacity: lock.snapshotMode ? 0 : 1

        Rectangle {
          width: 12
          height: 2
          anchors.verticalCenter: parent.verticalCenter
          color: lock.failedAttempts > 0 ? lock.brightCrimson : lock.tacticalCrimson
        }

        Text {
          text: lock.failedAttempts > 0
            ? lock.tr(lock.failedAttempts === 1 ? "1 CLEARANCE FAILURE" : "%1 CLEARANCE FAILURES").arg(lock.failedAttempts)
            : (lock.userName.toUpperCase() + "  •  VERIFY / ENTER")
          textFormat: Text.PlainText
          color: lock.failedAttempts > 0 ? lock.tacticalCrimson : lock.matteCarbon
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.weight: Font.DemiBold
          font.letterSpacing: 1.6
        }
      }
    }
  }
}
