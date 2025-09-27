import { useState } from "react";

function ToggleButton() {
  const [isOn, setIsOn] = useState(true);

  // function to toggle
  const handleClick = () => {
    setIsOn(!isOn); // flips true <-> false
  };

  return (
    <button 
      onClick={handleClick}
      style={{
        backgroundColor: isOn ? "green" : "red",
        color: "white",
        padding: "10px 20px",
        border: "none",
        borderRadius: "5px",
        cursor: "pointer"
      }}
    >
      {isOn ? "ON" : "OFF"}
    </button>
  );
}

export default ToggleButton;
