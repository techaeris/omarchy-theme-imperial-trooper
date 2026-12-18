// Imperial Trooper — Weathered Plastoid — Centered Plastoid Stencil Lockscreen Design
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Features a centered Visor Black stencil clock with Tactical Crimson colon and
// registration pips, framed by double hairline borders (#1c1d20 / #52565c) and
// tactical corner brackets over weathered Plastoid Off-White (#e9e8e4).
// Edit here or with:
//   omarchy-shell lock editDesign my-imperialplastoid
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 2

  // Imperial Trooper — Weathered Plastoid Light-Mode Palette
  readonly property color plastoidWhite: "#e9e8e4"
  readonly property color weatheredAsh: "#dcdad4"
  readonly property color armorSeam: "#c8c6c0"
  readonly property color scuffedDurasteel: "#cfcdc6"
  readonly property color cardSurface: Qt.rgba(233 / 255, 232 / 255, 228 / 255, 0.93)
  readonly property color inputFill: Qt.rgba(220 / 255, 218 / 255, 212 / 255, 0.96)
  readonly property color softShadow: Qt.rgba(20 / 255, 21 / 255, 23 / 255, 0.24)
  readonly property color visorBlack: "#141517"
  readonly property color deepObsidian: "#0a0a0b"
  readonly property color borderCarbon: "#1c1d20"
  readonly property color matteCarbon: "#3f4247"
  readonly property color gunmetalGrey: "#52565c"
  readonly property color steelGrey: "#6c7075"
  readonly property color tacticalCrimson: "#b8292f"
  readonly property color brightCrimson: "#d6363c"
  readonly property color fieldOlive: "#3a6b4c"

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
    ? (weather.condition.length > 0 ? weatherTemp + "  //  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Active Imperial Trooper wallpaper with restrained light-mode studio polish
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.05
    dim: 0.04
    contrast: 0.02
    vignette: true
    vignetteTop: 0.10
    vignetteMiddle: 0.0
    vignetteBottom: 0.14
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered Weathered Plastoid Stencil Clock Card with Tactical Corner Brackets
  Rectangle {
    id: plastoidCard
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(36, Math.min(72, lock.height * 0.056)))
    width: Math.max(clockCol.implicitWidth + 144, 560)
    height: clockCol.implicitHeight + 76
    radius: 2
    color: lock.cardSurface
    border.width: 2
    border.color: lock.borderCarbon
    clip: true

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.65
      shadowVerticalOffset: 8
    }

    // Inner Gunmetal Grey hairline border
    Rectangle {
      anchors.fill: parent
      anchors.margins: 7
      radius: 1
      color: "transparent"
      border.width: 1
      border.color: lock.withAlpha(lock.gunmetalGrey, 0.58)
    }

    // Tactical Corner Brackets (Visor Black L-ticks + Tactical Crimson 4x4 registration pips)
    Rectangle { x: 14; y: 14; width: 20; height: 2; color: lock.visorBlack }
    Rectangle { x: 14; y: 14; width: 2; height: 20; color: lock.visorBlack }
    Rectangle { x: 19; y: 19; width: 4; height: 4; color: lock.tacticalCrimson }

    Rectangle { x: parent.width - 34; y: 14; width: 20; height: 2; color: lock.visorBlack }
    Rectangle { x: parent.width - 16; y: 14; width: 2; height: 20; color: lock.visorBlack }
    Rectangle { x: parent.width - 23; y: 19; width: 4; height: 4; color: lock.tacticalCrimson }

    Rectangle { x: 14; y: parent.height - 16; width: 20; height: 2; color: lock.visorBlack }
    Rectangle { x: 14; y: parent.height - 34; width: 2; height: 20; color: lock.visorBlack }
    Rectangle { x: 19; y: parent.height - 23; width: 4; height: 4; color: lock.tacticalCrimson }

    Rectangle { x: parent.width - 34; y: parent.height - 16; width: 20; height: 2; color: lock.visorBlack }
    Rectangle { x: parent.width - 16; y: parent.height - 34; width: 2; height: 20; color: lock.visorBlack }
    Rectangle { x: parent.width - 23; y: parent.height - 23; width: 4; height: 4; color: lock.tacticalCrimson }

    Column {
      id: clockCol
      anchors.centerIn: parent
      spacing: 10

      // Tactical specification eyebrow
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 14

        Rectangle {
          width: 28; height: 2
          anchors.verticalCenter: parent.verticalCenter
          color: lock.visorBlack
        }

        Text {
          text: "IMPERIAL TROOPER  //  WEATHERED PLASTOID"
          textFormat: Text.PlainText
          color: lock.matteCarbon
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.88)
          font.weight: Font.Bold
          font.letterSpacing: 3.2
        }

        Rectangle {
          width: 28; height: 2
          anchors.verticalCenter: parent.verticalCenter
          color: lock.visorBlack
        }
      }

      // Centered Visor-Black Stencil Clock with Crimson Colon
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 8

        Text {
          text: lock.clock("HH")
          textFormat: Text.PlainText
          color: lock.deepObsidian
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 7.6)
          font.weight: Font.ExtraBold
          font.letterSpacing: 6
        }

        Text {
          text: ":"
          textFormat: Text.PlainText
          color: lock.tacticalCrimson
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 7.0)
          font.weight: Font.Bold
          anchors.verticalCenter: parent.verticalCenter
        }

        Text {
          text: lock.clock("mm")
          textFormat: Text.PlainText
          color: lock.visorBlack
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 7.6)
          font.weight: Font.ExtraBold
          font.letterSpacing: 6
        }
      }

      // Carbon hairline divider with centered Tactical Crimson diamond
      Item {
        anchors.horizontalCenter: parent.horizontalCenter
        width: Math.min(plastoidCard.width - 104, 430)
        height: 10

        Rectangle {
          anchors.verticalCenter: parent.verticalCenter
          width: parent.width
          height: 1
          color: lock.borderCarbon
        }

        Rectangle {
          anchors.centerIn: parent
          width: 6
          height: 6
          rotation: 45
          color: lock.tacticalCrimson
        }
      }

      // Date readout
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: (lock.date("dddd") + "  •  " + lock.date("MMMM d, yyyy")).toUpperCase()
        textFormat: Text.PlainText
        color: lock.visorBlack
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 1.04)
        font.weight: Font.DemiBold
        font.letterSpacing: 2.8
      }

      // Live weather readout
      Text {
        visible: lock.weatherDisplay.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: lock.weatherDisplay
        textFormat: Text.PlainText
        color: lock.gunmetalGrey
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.94)
        font.weight: Font.DemiBold
        font.letterSpacing: 2.2
      }
    }
  }

  // 3. Centered Plastoid Password Field & Tactical Status Bar
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.16)
    spacing: 14

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 368
      height: 50
      radius: 2
      outlineThickness: 2
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("ENTER CLEARANCE CODE")
      color: lock.inputFill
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

    Rectangle {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 1
      width: statusText.implicitWidth + 32
      height: 28
      radius: 2
      color: lock.cardSurface
      border.width: 1
      border.color: lock.failedAttempts > 0 ? lock.tacticalCrimson : lock.withAlpha(lock.gunmetalGrey, 0.55)

      Text {
        id: statusText
        anchors.centerIn: parent
        text: lock.failedAttempts > 0
          ? lock.tr(lock.failedAttempts === 1 ? "1 CLEARANCE FAILURE" : "%1 CLEARANCE FAILURES").arg(lock.failedAttempts)
          : (lock.userName.toUpperCase() + "  //  TK-421  •  PRESS ENTER")
        textFormat: Text.PlainText
        color: lock.failedAttempts > 0 ? lock.tacticalCrimson : lock.matteCarbon
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.86)
        font.weight: Font.Bold
        font.letterSpacing: 2.4
      }
    }
  }
}
