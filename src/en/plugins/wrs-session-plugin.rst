.. index:: WRSSession, Time a session with Tank

WRSSession Plugin
================================================================================

.. contents:: Contents
   :local:
   :depth: 2

Overview
------------------------------------------------------------------------------------------------

Time a competition from preparation to finish and save its history and scores. Requires the Body plugin.

Time a session with Tank
------------------------------------------------------------------------------------------------

#. Open ``Tank.cnoid``, select AISTSimulator while stopped and choose View - Show View - Session.
#. Choose Simulation time. Set Time limit to 30 s and Warning to 5 s. Click Start. The simulation begins after the countdown.
#. Use Pause and Resume to check the remaining time. After the session ends, click Save CSV to write the history, then Reset to return to Ready.

.. figure:: images/WRSSession.svg
   :align: center
   :alt: Ready Set time limit → Start Countdown and timing → Finish Save history as CSV

   Time a session with Tank

Session view defaults
------------------------------------------------------------------------------------------------

.. list-table:: Session view defaults
   :header-rows: 1
   :widths: 32 68

   * - Item
     - Description
   * - Clock
     - Simulation time. Select Real time to run the clock independently of the simulator.
   * - Preparation and countdown
     - 0 s and 5 s. Click Cancel during either phase to return to Ready.
   * - Time limit and warning
     - 900 s and 60 s. Adjust the limit with −10 s and +10 s.
   * - Settings
     - Choose the output directory, file base name and targets for automatic saving. Real time supports session history.

ScoreCounterItem and score displays
------------------------------------------------------------------------------------------------

In a project with scoring tasks, place one ScoreCounterItem under the simulator. Enable Link to session (off by default) to use the session clock. Open Score List to check task points, completion times and earned scores. Adjust editable points before starting. Choose Export Score from the tab menu to save the results.

LCD Score shows the total. The Display mode menu on the LCD Time tab offers simulation time remaining, session elapsed time and session time remaining.

For an ordinary simulation, enable Options - World Log File - Auto Save and choose a destination after stopping. Enable Time Stamp to distinguish runs. The startup option ``--start-live`` follows a world log while it is being written.

.. seealso::

   :doc:`wrs-session-extension-plugin`
